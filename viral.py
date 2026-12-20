import sys
from pathlib import Path
import numpy as np
import pandas as pd


def safe_divide(num, den):
    return np.where((den > 0) & pd.notna(den) & pd.notna(num), num / den, np.nan)


def main():
    input_path = Path("outputs/posts_clean.csv")
    if not input_path.exists():
        print("एरर: outputs/posts_clean.csv सापडली नाही. कृपया आधी clean.py रन करा.")
        sys.exit(1)

    df = pd.read_csv(input_path)

    required = ["post_id", "creator", "topic", "format", "views", "likes", "shares", "saves", "duration_sec", "avg_watch_time_sec"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        print("एरर: खालील आवश्यक कॉलम्स फाईलमध्ये नाहीत:", missing)
        sys.exit(1)

    for col in ["views", "likes", "shares", "saves", "duration_sec", "avg_watch_time_sec"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    weighted_actions = (3 * df["shares"]) + (2 * df["saves"]) + df["likes"]
    df["viral_score"] = safe_divide(weighted_actions, df["views"])
    df["save_to_share"] = safe_divide(df["saves"], df["shares"])
    df["watch_ratio"] = safe_divide(df["avg_watch_time_sec"], df["duration_sec"])

    out_dir = Path("outputs")
    out_dir.mkdir(exist_ok=True)
    df.to_csv(out_dir / "posts_metrics.csv", index=False, encoding="utf-8")

    by_topic = df.groupby("topic", dropna=False)[["viral_score", "save_to_share", "watch_ratio"]].mean().round(4)
    by_topic["post_count"] = df.groupby("topic", dropna=False)["post_id"].count()
    by_topic.to_csv(out_dir / "viral_by_topic.csv", encoding="utf-8")

    reels_b = df[(df["creator"] == "creator_B") & (df["content_type"] == "Reel")]
    by_format = reels_b.groupby("format", dropna=False)[["viral_score", "save_to_share", "watch_ratio"]].mean().round(4)
    by_format["post_count"] = reels_b.groupby("format", dropna=False)["post_id"].count()
    by_format.to_csv(out_dir / "viral_by_format.csv", encoding="utf-8")

    print("यशस्वी! खालील फाईल्स तयार झाल्या:")
    print("- outputs/posts_metrics.csv")
    print("- outputs/viral_by_topic.csv")
    print("- outputs/viral_by_format.csv")
    print("\n--- टॉपिकनुसार सरासरी ---")
    print(by_topic)
    print("\n--- फॉरमॅटनुसार सरासरी (फक्त creator_B Reels) ---")
    print(by_format)


if __name__ == "__main__":
    main()
