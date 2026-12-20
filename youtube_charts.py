import csv
import os
from collections import Counter
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator

CSV_PATH = os.path.join("outputs", "youtube_videos.csv")
CHART_DIR = os.path.join("outputs", "youtube_charts")


def parse_number(value):
    if value is None:
        return None
    text = str(value).strip()
    if text == "" or text.lower() == "unknown":
        return None
    try:
        return float(text)
    except ValueError:
        return None


def main():
    if not os.path.exists(CSV_PATH):
        print(f"File not found: {CSV_PATH}")
        return

    with open(CSV_PATH, "r", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    os.makedirs(CHART_DIR, exist_ok=True)

    # Chart 1: Video count by format (wrapped labels, integer y-axis)
    format_counts = Counter(r.get("format", "unknown") for r in rows)
    formats = sorted(format_counts.keys())
    display_labels = [lbl.replace(" (", "\n(") for lbl in formats]
    counts = [format_counts[k] for k in formats]

    fig, ax = plt.subplots(figsize=(8.5, 5))
    bars = ax.bar(display_labels, counts, color="#4C78A8", width=0.55)
    ax.set_title("YouTube Videos by Format (youtube_creator_A)")
    ax.set_ylabel("Video Count")
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))
    ax.set_ylim(0, max(counts) + 3 if counts else 5)
    for bar, val in zip(bars, counts):
        ax.text(bar.get_x() + bar.get_width() / 2, val + 0.3, str(val), ha="center")
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_DIR, "yt_format_counts.png"), dpi=150)
    plt.close(fig)

    # Chart 2: Views by video_id (formatted in millions)
    view_rows = []
    for r in rows:
        v = parse_number(r.get("views"))
        if v is not None:
            view_rows.append((r["video_id"], v))
    view_rows.sort(key=lambda x: x[1])

    fig, ax = plt.subplots(figsize=(9, 6.5))
    ax.barh([x[0] for x in view_rows], [x[1] for x in view_rows], color="#59A14F")
    ax.set_title("YouTube Views by video_id (youtube_creator_A)")
    ax.set_xlabel("Views (Millions)")
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, pos: f"{x / 1e6:.0f}M"))
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_DIR, "yt_views_by_video.png"), dpi=150)
    plt.close(fig)

    # Chart 3: likes_per_view (valid rows only; no direct comparison with Instagram)
    lpv_rows = []
    missing_lpv = 0
    for r in rows:
        lpv = parse_number(r.get("likes_per_view"))
        if lpv is not None:
            lpv_rows.append((r["video_id"], lpv))
        else:
            missing_lpv += 1
    lpv_rows.sort(key=lambda x: x[1])

    fig, ax = plt.subplots(figsize=(9, 6.5))
    ax.barh([x[0] for x in lpv_rows], [x[1] for x in lpv_rows], color="#F28E2B")
    ax.set_title(
        f"YouTube likes_per_view (n={len(lpv_rows)}, {missing_lpv} unknown excluded)\n"
        "No direct comparison with Instagram"
    )
    ax.set_xlabel("likes_per_view")
    fig.tight_layout()
    fig.savefig(os.path.join(CHART_DIR, "yt_likes_per_view.png"), dpi=150)
    plt.close(fig)

    print(f"Saved 3 charts to {CHART_DIR}")


if __name__ == "__main__":
    main()