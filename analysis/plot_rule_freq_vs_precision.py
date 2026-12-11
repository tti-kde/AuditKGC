"""Scatter plot: precision (x) vs. rescue depth (y) per dataset.

Each point = one unique (relation, pattern_id) pair for (+) patterns across all llm_ranks.
Only patterns cited in ≥ MIN_RATE of their relation's candidates are included.

  X : precision  = P(is_positive | pattern cited, any rank) (%)
  Y : delta rank = median(kgc_rank − llm_rank) for positive candidates
      positive = LLM improved rank vs baseline; negative = LLM demoted the candidate

Quadrant interpretation:
  High prec, High rescue → ideal pattern (reliable AND surfaces buried positives)
  Low  prec, High rescue → risky rescuer (noisy but occasionally finds buried positives)
  High prec, Low  rescue → safe confirmer (reliable but confirms what baseline already knew)
  Low  prec, Low  rescue → noise (unreliable and no rescue value)

Color:  T (2.x) = blue, S (3.x) = orange, G (4.x) = green
Marker: ▲ = Deterministic, ○ = Semantic
"""

import json
import math
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.collections import PathCollection

OUTPUTS_DIR = Path(__file__).parent / "outputs"

DATASETS: list[tuple[str, str]] = [
    ("WN18RR", "wn18rr_llm_results.jsonl"),
    ("UMLS", "umls_llm_results.jsonl"),
    ("YAGO3-10", "yago3-10_llm_results.jsonl"),
]

PAT_RE = re.compile(r"Pattern ([\d.]+[a-zA-Z]*) \(([+-])\)")

# ACL/EMNLP double-column width (6.30 in)
DOUBLE_COLUMN_WIDTH = 6.30

CAT_COLOR: dict[str, str] = {"T": "#4878d0", "S": "#ee854a", "G": "#6acc65"}

MIN_RATE = 0.0  # minimum citation rate to include a pattern
MIN_FREQ = 0  # minimum absolute citation count to include a pattern


def pattern_category(pat_id: str) -> str:
    """Map pattern number prefix to T/S/G."""
    prefix = pat_id.split(".")[0]
    return {"2": "T", "3": "S", "4": "G"}.get(prefix, "?")


def compute_pattern_stats(
    path: Path,
) -> dict[tuple[str, str], tuple[float, float]]:
    """Return {(relation, pattern_id): (precision_%, median_delta_rank)} for (+) patterns.

    All llm_ranks are considered (not only rank 1).
    precision    = P(is_positive | pattern cited at any rank)
    delta_rank   = median(kgc_rank - llm_rank) for positive candidates
                   positive = LLM improved rank vs baseline; negative = demoted.
    Patterns cited in fewer than MIN_RATE of their relation's candidates are excluded.
    """
    freq: Counter[tuple[str, str]] = Counter()
    hits: Counter[tuple[str, str]] = Counter()
    deltas: dict[tuple[str, str], list[int]] = defaultdict(list)
    rel_total: Counter[str] = Counter()

    with path.open() as f:
        for line in f:
            d = json.loads(line)
            is_p: bool = bool(d.get("is_positive", False))
            rel: str = d.get("relation", "")
            # Use filtered ranks for delta computation (consistent with filtered eval)
            kgc_rank: int | None = d.get("filtered_kgc_rank") or d.get("kgc_rank")
            llm_rank: int | None = d.get("filtered_llm_rank") or d.get("llm_rank")
            rel_total[rel] += 1
            for pat in d.get("patterns", []):
                m = PAT_RE.search(pat)
                if not m or m.group(2) != "+":
                    continue
                key = (rel, m.group(1))
                freq[key] += 1
                if is_p:
                    hits[key] += 1
                    if (
                        kgc_rank is not None
                        and kgc_rank > 0
                        and llm_rank is not None
                        and llm_rank > 0
                    ):
                        deltas[key].append(kgc_rank - llm_rank)

    return {
        k: (hits[k] / freq[k] * 100, statistics.median(deltas[k]))
        for k in freq
        if freq[k] / rel_total[k[0]] >= MIN_RATE
        and freq[k] >= MIN_FREQ
        and deltas[k]  # only patterns with ≥1 correct promotion
    }


_CAT_ORDER: list[str] = ["T", "S", "G"]
_CAT_LABEL: dict[str, str] = {"T": "Textual", "S": "Structural", "G": "General"}


def main() -> None:
    # Canvas width is exactly the ACL \textwidth (455.24pt), and the figure is saved
    # without a tight bounding box, so \includegraphics[width=\linewidth] applies no
    # scaling and figure-internal text prints at exactly `label_size`. Text is set to the
    # 10pt caption size; the height is raised from 2.0 in to fit the larger labels.
    label_size = 10
    fig, axes = plt.subplots(1, 3, figsize=(455.24411 / 72.0, 2.1), sharey=False)

    scatter_handles: list[PathCollection] = []

    for ax, (label, fname) in zip(axes, DATASETS, strict=False):
        path = OUTPUTS_DIR / fname
        if not path.exists():
            raise FileNotFoundError(f"Missing: {path}")
        stats = compute_pattern_stats(path)
        if not stats:
            ax.set_title(label, fontsize=label_size, pad=3)
            continue

        # Horizontal reference at y=0: above = LLM improved, below = LLM hurt
        ax.axhline(0, color="gray", lw=0.7, ls="--", zorder=1)

        # Group points by category for clean z-ordering
        cat_xy: dict[str, tuple[list[float], list[float]]] = {
            c: ([], []) for c in _CAT_ORDER
        }
        for (_, pat_id), (prec, rescue) in stats.items():
            cat = pattern_category(pat_id)
            if cat in cat_xy:
                cat_xy[cat][0].append(prec)
                cat_xy[cat][1].append(rescue)

        for cat in _CAT_ORDER:
            xs, ys = cat_xy[cat]
            if not xs:
                continue
            sc = ax.scatter(
                xs,
                ys,
                color=CAT_COLOR[cat],
                alpha=0.6,
                edgecolors="none",
                marker="o",
                s=10,
                zorder=2,
            )
            if ax is axes[0]:
                scatter_handles.append(sc)

            # 重心（平均値）のプロット
            if len(xs) > 0:
                mean_x = statistics.mean(xs)
                mean_y = statistics.mean(ys)

                # 重心の星マーク
                ax.scatter(
                    mean_x,
                    mean_y,
                    facecolors=CAT_COLOR[cat],
                    edgecolors="black",
                    linewidths=0.8,
                    marker="*",
                    s=150,
                    zorder=4,
                )

        ax.set_title(label, fontsize=label_size, pad=3)
        ax.set_xlabel("Precision (%)", fontsize=label_size)
        ax.set_xticks([0, 50, 100])
        if ax is axes[0]:
            ax.set_ylabel("Median \u0394rank", fontsize=label_size)
        ax.set_xlim(-2, 105)

        all_y = [y for c in _CAT_ORDER for y in cat_xy[c][1]]
        # Y軸のズーム：平均値（★）の差が最もクリアに見えるように、平均値ベースでズーム範囲を決定する
        means_y = [statistics.mean(cat_xy[c][1]) for c in _CAT_ORDER if cat_xy[c][1]]
        if means_y:
            min_mean = min(means_y)
            max_mean = max(means_y)
            y_range = max_mean - min_mean
            margin = max(1.5, y_range * 1.5)

            y_bottom = min(-1.0, min_mean - margin)
            y_top = max(1.0, max_mean + margin)

            # UMLSのように平均が0付近に潰れている場合は最低限の幅を確保
            if y_top - y_bottom < 4.0:
                y_top = y_bottom + 4.0

            visible_y = [y for y in all_y if y_bottom <= y <= y_top]
            if visible_y:
                y_bottom = min(visible_y) - 0.5
                y_top = max(visible_y) + 0.5

            ax.set_ylim(y_bottom, y_top)

        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(labelsize=label_size)
        y_bottom, y_top = ax.get_ylim()
        ax.set_yticks(
            [
                tick
                for tick in range(math.floor(y_bottom) - 1, math.ceil(y_top) + 2)
                if y_bottom < tick < y_top
            ]
        )

    fig.legend(
        handles=scatter_handles,
        labels=[_CAT_LABEL[c] for c in _CAT_ORDER],
        loc="lower center",
        ncol=3,
        fontsize=label_size,
        bbox_to_anchor=(0.5, 0.0),
        frameon=False,
        columnspacing=1.4,
        handletextpad=0.35,
    )

    out_path = OUTPUTS_DIR / "rule_freq_vs_precision.pdf"
    fig.subplots_adjust(left=0.075, right=0.99, bottom=0.30, top=0.92, wspace=0.22)
    fig.savefig(out_path)
    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()
