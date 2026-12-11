"""Plot 100% stacked bar chart of pattern-type distribution for positive triples.

Pattern categories:
  2.x → Textual
  3.x → Structural
  4.x → General
"""

import json
import re
from collections import defaultdict
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

OUTPUTS_DIR = Path(__file__).parent / "outputs"

DATASETS: list[tuple[str, str]] = [
    ("WN18RR", "wn18rr_llm_results.jsonl"),
    ("UMLS", "umls_llm_results.jsonl"),
    ("YAGO3-10", "yago3-10_llm_results.jsonl"),
]

CATEGORY_RE = re.compile(r"Pattern (\d+)\.")
CATEGORY_MAP = {"2": "Textual", "3": "Structural", "4": "General"}
COLORS = {"Textual": "#4878d0", "Structural": "#ee854a", "General": "#6acc65"}
CATEGORIES = ["Textual", "Structural", "General"]


def count_pattern_types(path: Path) -> dict[str, int]:
    """Count pattern-type mentions across is_positive=True triples."""
    counts: dict[str, int] = defaultdict(int)
    with path.open() as f:
        for line in f:
            d = json.loads(line)
            if not d.get("is_positive"):
                continue
            for pat in d.get("patterns", []):
                m = CATEGORY_RE.search(pat)
                if m and m.group(1) in CATEGORY_MAP:
                    counts[CATEGORY_MAP[m.group(1)]] += 1
    return counts


def main() -> None:
    dataset_counts: list[tuple[str, dict[str, int]]] = []
    for label, fname in DATASETS:
        path = OUTPUTS_DIR / fname
        if not path.exists():
            raise FileNotFoundError(f"Missing: {path}")
        dataset_counts.append((label, count_pattern_types(path)))

    # Build ratio matrix: shape (n_datasets, n_categories)
    labels = [d for d, _ in dataset_counts]
    matrix = np.zeros((len(labels), len(CATEGORIES)))
    for i, (_, counts) in enumerate(dataset_counts):
        total = sum(counts.values())
        if total > 0:
            for j, cat in enumerate(CATEGORIES):
                matrix[i, j] = counts.get(cat, 0) / total * 100

    # Canvas width is exactly the ACL \columnwidth (219.09pt), and the figure is saved
    # without a tight bounding box, so \includegraphics[width=\linewidth] applies no
    # scaling and figure-internal text prints at exactly `label_size`. Text is set to the
    # 10pt caption size so that nothing in the figure is smaller than its caption.
    single_column_width = 219.08614 / 72.0
    label_size = 10
    fig, ax = plt.subplots(figsize=(single_column_width, 1.95))
    x = np.arange(len(labels))
    bottoms = np.zeros(len(labels))

    for j, cat in enumerate(CATEGORIES):
        vals = matrix[:, j]
        ax.bar(x, vals, bottom=bottoms, color=COLORS[cat], label=cat, width=0.65)
        # Annotate if slice is wide enough
        for i, (v, b) in enumerate(zip(vals, bottoms, strict=False)):
            if v >= 5:
                ax.text(
                    x[i],
                    b + v / 2,
                    f"{v:.1f}%",
                    ha="center",
                    va="center",
                    fontsize=label_size,
                    color="white",
                    fontweight="bold",
                )
        bottoms += vals

    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=label_size)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:.0f}%"))
    ax.set_ylim(0, 100)
    ax.set_ylabel("Pattern type share (%)", fontsize=label_size)
    # No in-figure title: the scope ("citations on correct answers") is stated in the
    # LaTeX caption, which keeps the figure self-contained without duplicating text.
    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.46, -0.13),
        ncol=3,
        fontsize=label_size,
        frameon=False,
        columnspacing=0.7,
        handletextpad=0.35,
        handlelength=1.1,
        borderaxespad=0.0,
    )
    ax.spines[["top", "right"]].set_visible(False)
    ax.tick_params(labelsize=label_size)

    out_path = OUTPUTS_DIR / "pattern_dominance.pdf"
    fig.subplots_adjust(left=0.25, right=0.995, bottom=0.28, top=0.985)
    fig.savefig(out_path)
    print(f"Saved: {out_path}")

    # Print raw numbers
    print(f"\n{'Dataset':<12} {'Textual':>10} {'Structural':>12} {'General':>9}")
    for label, counts in dataset_counts:
        total = sum(counts.values())
        if total == 0:
            print(f"{label:<12} (no patterns found)")
            continue
        print(
            f"{label:<12} "
            f"{counts.get('Textual', 0):>6} ({counts.get('Textual', 0) / total * 100:4.1f}%)  "
            f"{counts.get('Structural', 0):>6} ({counts.get('Structural', 0) / total * 100:4.1f}%)  "
            f"{counts.get('General', 0):>5} ({counts.get('General', 0) / total * 100:4.1f}%)"
        )


if __name__ == "__main__":
    main()
