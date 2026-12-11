"""GCS storage operations for batch processing."""

import os
from pathlib import Path

from dotenv import load_dotenv
from google.cloud import storage

load_dotenv()

GOOGLE_CLOUD_PROJECT = os.getenv("GOOGLE_CLOUD_PROJECT")
GCS_BUCKET = os.getenv("GCS_BUCKET")


def upload_to_gcs(local_file: Path, gcs_path: str) -> str:
    """Upload file to Google Cloud Storage.

    Args:
        local_file: Path to local file
        gcs_path: Path in GCS bucket (without gs://bucket_name/)

    Returns:
        Full GCS URI (gs://bucket_name/path)
    """
    if not GOOGLE_CLOUD_PROJECT:
        raise ValueError("GOOGLE_CLOUD_PROJECT environment variable is not set")
    if not GCS_BUCKET:
        raise ValueError("GCS_BUCKET environment variable is not set")
    storage_client = storage.Client(project=GOOGLE_CLOUD_PROJECT)
    bucket = storage_client.bucket(GCS_BUCKET)
    blob = bucket.blob(gcs_path)

    blob.upload_from_filename(str(local_file))
    return f"gs://{GCS_BUCKET}/{gcs_path}"


def download_from_gcs(gcs_uri: str, local_file: Path) -> None:
    """Download file(s) from GCS.

    If expected to download a single file resulting from a batch job,
    it handles looking for JSONL files in the prefix.
    """
    parts = gcs_uri.replace("gs://", "").split("/", 1)
    bucket_name = parts[0]
    blob_path = parts[1] if len(parts) > 1 else ""

    if not GOOGLE_CLOUD_PROJECT:
        raise ValueError("GOOGLE_CLOUD_PROJECT environment variable is not set")
    storage_client = storage.Client(project=GOOGLE_CLOUD_PROJECT)
    bucket = storage_client.bucket(bucket_name)

    # Check if exact match exists as a file first
    blob = bucket.blob(blob_path)
    if blob.exists():
        blob.download_to_filename(str(local_file))
        return

    # Treat as prefix for JSONL files (common for batch outputs)
    jsonl_blobs = sorted(
        [b for b in bucket.list_blobs(prefix=blob_path) if b.name.endswith(".jsonl")],
        key=lambda b: b.name,
    )

    if not jsonl_blobs:
        raise FileNotFoundError(f"No JSONL file found in {gcs_uri}")

    with local_file.open("w", encoding="utf-8") as outfile:
        for blob in jsonl_blobs:
            content = blob.download_as_text(encoding="utf-8")
            outfile.write(content)
            if not content.endswith("\n"):
                outfile.write("\n")


def delete_gcs_path(gcs_uri: str) -> None:
    """Delete files from GCS (file or directory).

    Args:
        gcs_uri: GCS URI in format gs://bucket/path
    """
    parts = gcs_uri.replace("gs://", "").split("/", 1)
    bucket_name = parts[0]
    blob_path = parts[1] if len(parts) > 1 else ""

    if not GOOGLE_CLOUD_PROJECT:
        raise ValueError("GOOGLE_CLOUD_PROJECT environment variable is not set")
    storage_client = storage.Client(project=GOOGLE_CLOUD_PROJECT)
    bucket = storage_client.bucket(bucket_name)

    # List all blobs with the prefix
    blobs = list(bucket.list_blobs(prefix=blob_path))

    if not blobs:
        return

    for blob in blobs:
        blob.delete()
