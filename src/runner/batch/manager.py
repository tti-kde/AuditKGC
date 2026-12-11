"""Core manager for executing batch jobs."""

import json
import os
import time
import uuid
from pathlib import Path
from typing import Any

import requests
from dotenv import load_dotenv
from google import genai  # pyright: ignore[reportAttributeAccessIssue]
from google.auth import default
from google.auth.transport.requests import Request
from google.genai.types import CreateBatchJobConfig, HttpOptions, JobState

from . import gemini, openai, reporting, storage

load_dotenv()

GOOGLE_CLOUD_PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
GOOGLE_CLOUD_LOCATION = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")
GCS_BUCKET = os.getenv("GCS_BUCKET")


def load_prompts(input_file: Path) -> list[dict[str, Any]]:
    """Load prompts from input file."""
    prompts = []
    skipped = 0
    with input_file.open(encoding="utf-8") as f:
        for line in f:
            data = json.loads(line)
            if data.get("metadata", {}).get("skip_llm", False):
                skipped += 1
                continue
            prompts.append(data)

    if skipped > 0:
        print(f"Skipped {skipped} prompts natively due to 'skip_llm' flag.")

    return prompts


def get_client(model_name: str = "") -> genai.Client:
    """Get Vertex AI Client.

    Preview models require the global location — they are not registered
    in regional batchPredictionJobs endpoints (e.g. us-central1).
    GA models use the location from GOOGLE_CLOUD_LOCATION (default: us-central1).
    """
    location = "global" if "preview" in model_name.lower() else GOOGLE_CLOUD_LOCATION
    return genai.Client(
        http_options=HttpOptions(api_version="v1beta1"),
        vertexai=True,
        project=GOOGLE_CLOUD_PROJECT,
        location=location,
    )


def execute_batch_openai(
    input_file: Path,
    output_file: Path,
    output_dir: Path,
    cost_report_file: Path | None = None,
    model_name: str = "gpt-oss-120b",
    preserve_fields: list[str] | None = None,
    temperature: float = 0.0,
    max_output_tokens: int = 8192,
) -> None:
    """Execute batch API processing for OpenAI models."""
    credentials, _ = default()
    credentials.refresh(Request())  # pyright: ignore
    access_token = credentials.token  # pyright: ignore

    prompts = load_prompts(input_file)
    print(f"Loaded {len(prompts)} prompts from {input_file}")

    batch_input_file = (
        output_dir / f"batch_input_{int(time.time())}_{uuid.uuid4().hex[:8]}.jsonl"
    )
    print("Creating batch input file (OpenAI format)...")
    openai.create_batch_input_openai(
        prompts, batch_input_file, model_name, temperature, max_output_tokens
    )
    print(f"Batch input file created: {batch_input_file}")

    print("Uploading batch input to GCS...")
    gcs_input_path = f"batch_inputs/{batch_input_file.name}"
    gcs_input_uri = storage.upload_to_gcs(batch_input_file, gcs_input_path)
    print(f"Uploaded to {gcs_input_uri}")

    normalized_model = openai.normalize_model_name(
        model_name, for_batch_prediction=True
    )
    print(f"Creating batch prediction job for {model_name}...")

    timestamp = int(time.time())
    gcs_output_uri = f"gs://{GCS_BUCKET}/batch_outputs/{timestamp}/"

    api_endpoint = f"https://{GOOGLE_CLOUD_LOCATION}-aiplatform.googleapis.com"
    create_job_url = f"{api_endpoint}/v1/projects/{GOOGLE_CLOUD_PROJECT}/locations/{GOOGLE_CLOUD_LOCATION}/batchPredictionJobs"

    headers = {
        "Authorization": f"Bearer {access_token}",
        "Content-Type": "application/json; charset=utf-8",
    }

    job_request = {
        "displayName": f"batch_{model_name}_{timestamp}",
        "model": normalized_model,
        "inputConfig": {
            "instancesFormat": "jsonl",
            "gcsSource": {"uris": [gcs_input_uri]},
        },
        "outputConfig": {
            "predictionsFormat": "jsonl",
            "gcsDestination": {"outputUriPrefix": gcs_output_uri},
        },
    }

    response = requests.post(create_job_url, headers=headers, json=job_request)
    response.raise_for_status()
    job_data = response.json()
    job_name = job_data["name"]
    print(f"Batch job created: {job_name}")

    # Polling
    max_wait_hours = 72
    start_time = time.time()
    last_log_time = start_time
    state = "UNKNOWN"

    while True:
        elapsed_hours = (time.time() - start_time) / 3600
        if elapsed_hours > max_wait_hours:
            raise TimeoutError(f"Batch job exceeded timeout of {max_wait_hours} hours")

        if not credentials.valid:  # pyright: ignore
            credentials.refresh(Request())  # pyright: ignore
            headers["Authorization"] = f"Bearer {credentials.token}"  # pyright: ignore

        get_job_url = f"{api_endpoint}/v1/{job_name}"
        response = requests.get(get_job_url, headers=headers)
        response.raise_for_status()
        job_data = response.json()
        state = job_data.get("state", "UNKNOWN")

        now = time.time()
        if now - last_log_time >= 60:
            print(f"Job state: {state} (elapsed: {elapsed_hours:.1f}h)")
            last_log_time = now

        if state in ["JOB_STATE_SUCCEEDED", "JOB_STATE_FAILED", "JOB_STATE_CANCELLED"]:
            break
        time.sleep(30)

    if state == "JOB_STATE_SUCCEEDED":
        print(f"\nJob succeeded! Downloading results from {gcs_output_uri}")
        temp_batch_output = output_dir / f"batch_output_raw_{timestamp}.jsonl"
        storage.download_from_gcs(gcs_output_uri, temp_batch_output)

        print("Processing batch results...")
        progress = {
            "processed_count": 0,
            "total_input_tokens": 0,
            "total_output_tokens": 0,
            "successful_requests": 0,
            "failed_requests": 0,
        }

        prompts_map = {p["case_id"]: p for p in prompts}

        with (
            temp_batch_output.open(encoding="utf-8") as input_f,
            output_file.open("w", encoding="utf-8") as output_f,
        ):
            for line_text in input_f:
                stripped_line = line_text.strip()
                if not stripped_line:
                    continue
                batch_result = json.loads(stripped_line)
                case_id = batch_result.get("custom_id", "")
                prompt_data = prompts_map.get(case_id, {})

                result = {"case_id": case_id}
                if preserve_fields:
                    for field in preserve_fields:
                        if field in prompt_data:
                            result[field] = prompt_data[field]

                if "error" in batch_result:
                    print(f"Error in response for {case_id}: {batch_result['error']}")
                    progress["failed_requests"] += 1
                    continue

                response_data = batch_result.get("response", {}).get("body", {})
                if "choices" in response_data:
                    choice = response_data["choices"][0]
                    message = choice.get("message", {})
                    response_text = message.get("content", "")
                    usage = response_data.get("usage", {})
                    input_tokens = usage.get("prompt_tokens", 0)
                    output_tokens = usage.get("completion_tokens", 0)

                    progress["total_input_tokens"] += input_tokens
                    progress["total_output_tokens"] += output_tokens
                    progress["successful_requests"] += 1

                    result.update(
                        {
                            "llm_response": response_text,
                            "input_tokens": input_tokens,
                            "output_tokens": output_tokens,
                            "raw_response_metadata": response_data,
                        }
                    )
                    output_f.write(json.dumps(result, ensure_ascii=False) + "\n")
                    progress["processed_count"] += 1
                else:
                    progress["failed_requests"] += 1

        if cost_report_file:
            cost_report = reporting.create_cost_report(progress, model_name)
            with cost_report_file.open("w", encoding="utf-8") as f:
                json.dump(cost_report, f, ensure_ascii=False, indent=2)

        reporting.print_summary(progress, model_name)

        # Cleanup
        temp_batch_output.unlink()
        batch_input_file.unlink()
        storage.delete_gcs_path(gcs_input_uri)
        storage.delete_gcs_path(gcs_output_uri)

    else:
        raise RuntimeError(f"Batch job ended with state: {state}")


def execute_batch_gemini(
    input_file: Path,
    output_file: Path,
    output_dir: Path,
    cost_report_file: Path | None = None,
    model_name: str = "gemini-2.5-flash-lite",
    enable_thinking: bool = True,
    preserve_fields: list[str] | None = None,
    temperature: float = 0.0,
    max_output_tokens: int = 8192,
) -> None:
    """Execute batch API processing for Gemini models."""
    client = get_client(model_name)
    prompts = load_prompts(input_file)
    if not prompts:
        print(f"No prompts found in {input_file}. Skipping batch job.")
        return
    print(f"Loaded {len(prompts)} prompts from {input_file}")

    batch_input_file = (
        output_dir / f"batch_input_{int(time.time())}_{uuid.uuid4().hex[:8]}.jsonl"
    )
    print("Creating batch input file...")
    gemini.create_batch_input_gemini(
        prompts, batch_input_file, enable_thinking, temperature, max_output_tokens
    )
    print(f"Batch input file created: {batch_input_file}")

    print("Uploading batch input to GCS...")
    gcs_input_path = f"batch_inputs/{batch_input_file.name}"
    gcs_input_uri = storage.upload_to_gcs(batch_input_file, gcs_input_path)
    print(f"Uploaded to {gcs_input_uri}")

    normalized_model = gemini.normalize_model_name(model_name)
    print(f"Creating batch job for model {model_name}...")
    timestamp = int(time.time())
    gcs_output_uri = f"gs://{GCS_BUCKET}/batch_outputs/{timestamp}/"

    job = client.batches.create(
        model=normalized_model,
        src=gcs_input_uri,
        config=CreateBatchJobConfig(dest=gcs_output_uri),
    )
    print(f"Batch job created: {job.name}")

    # Polling
    max_wait_hours = 72
    start_time = time.time()
    last_log_time = start_time

    while job.state not in [
        JobState.JOB_STATE_SUCCEEDED,
        JobState.JOB_STATE_FAILED,
        JobState.JOB_STATE_CANCELLED,
    ]:
        elapsed_hours = (time.time() - start_time) / 3600
        if elapsed_hours > max_wait_hours:
            raise TimeoutError(f"Batch job exceeded timeout of {max_wait_hours} hours")

        time.sleep(30)
        # Re-fetch job
        if job.name:
            job = client.batches.get(name=job.name)

        now = time.time()
        if now - last_log_time >= 60:
            print(f"Job state: {job.state} (elapsed: {elapsed_hours:.1f}h)")
            last_log_time = now

    if job.state == JobState.JOB_STATE_SUCCEEDED:
        print(f"\nJob succeeded! Downloading results from {gcs_output_uri}")
        temp_batch_output = output_dir / f"batch_output_raw_{timestamp}.jsonl"
        storage.download_from_gcs(gcs_output_uri, temp_batch_output)

        print("Processing batch results...")
        progress = {
            "processed_count": 0,
            "total_input_tokens": 0,
            "total_output_tokens": 0,
            "total_candidate_tokens": 0,
            "total_thinking_tokens": 0,
            "successful_requests": 0,
            "failed_requests": 0,
        }

        prompts_map = {p["case_id"]: p for p in prompts}

        with (
            temp_batch_output.open(encoding="utf-8") as input_f,
            output_file.open("w", encoding="utf-8") as output_f,
        ):
            for line_text in input_f:
                stripped_line = line_text.strip()
                if not stripped_line:
                    continue
                batch_result = json.loads(stripped_line)
                case_id = batch_result.get("case_id")
                if not case_id:
                    continue

                prompt_data = prompts_map.get(case_id, {})
                result = {"case_id": case_id}

                if preserve_fields:
                    for field in preserve_fields:
                        if field in prompt_data:
                            result[field] = prompt_data[field]

                response_data = batch_result.get("response", {})
                if "error" in response_data:
                    print(f"Error for {case_id}: {response_data['error']}")
                    progress["failed_requests"] += 1
                    continue

                response_text, thinking, in_tokens, cand_tokens, thought_tokens = (
                    gemini.parse_gemini_response(response_data)
                )

                if (
                    not response_text
                    and not thinking
                    and "candidates" not in response_data
                ):
                    # Possibly blocked or empty
                    print(f"No candidates for {case_id}")
                    progress["failed_requests"] += 1
                    continue

                progress["total_input_tokens"] += in_tokens
                progress["total_candidate_tokens"] += cand_tokens
                progress["total_thinking_tokens"] += thought_tokens
                progress["total_output_tokens"] += cand_tokens + thought_tokens
                progress["successful_requests"] += 1

                result.update(
                    {
                        "thinking": thinking,
                        "llm_response": response_text,
                        "input_tokens": in_tokens,
                        "candidate_tokens": cand_tokens,
                        "thinking_tokens": thought_tokens,
                        "output_tokens": cand_tokens + thought_tokens,
                        "raw_response_metadata": response_data,
                    }
                )

                output_f.write(json.dumps(result, ensure_ascii=False) + "\n")
                progress["processed_count"] += 1

        if cost_report_file:
            cost_report = reporting.create_cost_report(progress, model_name)
            with cost_report_file.open("w", encoding="utf-8") as f:
                json.dump(cost_report, f, ensure_ascii=False, indent=2)

        reporting.print_summary(progress, model_name)

        # Cleanup
        temp_batch_output.unlink()
        batch_input_file.unlink()
        storage.delete_gcs_path(gcs_input_uri)
        storage.delete_gcs_path(gcs_output_uri)

    else:
        error_msg = f"Batch job ended with state: {job.state}"
        if hasattr(job, "error") and job.error:
            error_msg += f". Error: {job.error}"
        raise RuntimeError(error_msg)


def execute_batch(
    input_file: Path,
    output_file: Path,
    output_dir: Path,
    cost_report_file: Path | None = None,
    model_name: str = "gemini-2.5-flash-lite",
    enable_thinking: bool = True,
    preserve_fields: list[str] | None = None,
    temperature: float = 0.0,
    max_output_tokens: int = 8192,
) -> None:
    """Execute batch API processing (routes to appropriate backend)."""
    output_dir.mkdir(parents=True, exist_ok=True)

    if openai.is_openai_model(model_name):
        print(f"Detected OpenAI model: {model_name}")
        execute_batch_openai(
            input_file,
            output_file,
            output_dir,
            cost_report_file,
            model_name,
            preserve_fields,
            temperature,
            max_output_tokens,
        )
    else:
        print(f"Detected Gemini model: {model_name}")
        execute_batch_gemini(
            input_file,
            output_file,
            output_dir,
            cost_report_file,
            model_name,
            enable_thinking,
            preserve_fields,
            temperature,
            max_output_tokens,
        )
