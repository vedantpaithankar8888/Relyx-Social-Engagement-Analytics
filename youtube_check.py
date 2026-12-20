import csv
import os
import statistics
from collections import Counter

CSV_PATH = os.path.join("outputs", "youtube_videos.csv")

EXPECTED_COLUMNS = [
    "platform",
    "video_id",
    "creator_label",
    "published_date",
    "duration_sec",
    "format",
    "views",
    "likes",
    "comments",
    "shares",
    "saves",
    "avg_watch_time_sec",
    "likes_per_view",
    "notes",
]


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
        reader = csv.DictReader(f)
        columns = reader.fieldnames or []
        rows = list(reader)

    print(f"Rows: {len(rows)}")
    print(f"Columns match expected: {columns == EXPECTED_COLUMNS}")
    if columns != EXPECTED_COLUMNS:
        print(f"Found columns: {columns}")

    print("\nUnknown counts by column:")
    total_unknown = 0
    for col in columns:
        count = sum(1 for r in rows if (r.get(col) or "").strip().lower() == "unknown")
        total_unknown += count
        if count > 0:
            print(f"  {col}: {count}")
    print(f"Total unknown cells: {total_unknown}")

    format_counts = Counter(r.get("format", "unknown") for r in rows)
    print("\nVideo count by format:")
    for fmt, count in sorted(format_counts.items()):
        print(f"  {fmt}: {count}")

    lpv_values = [v for r in rows if (v := parse_number(r.get("likes_per_view"))) is not None]
    print("\nlikes_per_view summary (valid rows only):")
    if lpv_values:
        print(f"  valid_count: {len(lpv_values)}")
        print(f"  min: {min(lpv_values):.6f}")
        print(f"  max: {max(lpv_values):.6f}")
        print(f"  avg: {statistics.mean(lpv_values):.6f}")
        print(f"  median: {statistics.median(lpv_values):.6f}")
    else:
        print("  No valid likes_per_view values found.")

    url_hits = 0
    for r in rows:
        for val in r.values():
            if val and ("http://" in val.lower() or "https://" in val.lower()):
                url_hits += 1
    labels = sorted({r.get("creator_label", "") for r in rows})
    print("\nPrivacy checks:")
    print(f"  creator_label values: {labels}")
    print(f"  channel_id column present: {'channel_id' in columns}")
    print(f"  cells containing URLs: {url_hits}")


if __name__ == "__main__":
    main()