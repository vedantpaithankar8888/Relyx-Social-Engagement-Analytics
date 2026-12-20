import sys
from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = [
    "post_id", "creator", "platform", "content_type", "date", "post_time",
    "topic", "format", "hook", "duration_sec", "caption_words", "slide_count",
    "reach", "views", "likes", "comments", "shares", "reposts", "saves",
    "avg_watch_time_sec", "skip_rate_pct", "follows", "followers_at_post",
    "collab", "notes"
]

NUMERIC_COLUMNS = [
    "duration_sec", "caption_words", "slide_count", "reach", "views", "likes",
    "comments", "shares", "reposts", "saves", "avg_watch_time_sec",
    "skip_rate_pct", "follows", "followers_at_post"
]

VALID_CREATORS = {"creator_A", "creator_B"}
VALID_FORMATS = {"Short", "Medium", "Long", "unknown"}


def main():
    if Path("posts.csv").exists():
        input_path = Path("posts.csv")
    elif Path("test_posts.csv").exists():
        input_path = Path("test_posts.csv")
        print("सूचना: posts.csv सापडली नाही, म्हणून test_posts.csv (SYNTHETIC) वापरत आहोत.")
    else:
        print("एरर: posts.csv किंवा test_posts.csv फाईल सापडली नाही. कृपया ती फोल्डरमध्ये ठेवा.")
        sys.exit(1)

    df = pd.read_csv(input_path)

    missing_cols = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing_cols:
        print("एरर: खालील आवश्यक कॉलम्स फाईलमध्ये नाहीत:", missing_cols)
        sys.exit(1)

    for col in NUMERIC_COLUMNS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    bad_creators = set(df["creator"].dropna().astype(str)) - VALID_CREATORS
    if bad_creators:
        print(f"इशारा (Warning): अवैध creator व्हॅल्यूज सापडल्या: {bad_creators}")

    bad_formats = set(df["format"].dropna().astype(str)) - VALID_FORMATS
    if bad_formats:
        print(f"इशारा (Warning): अवैध format व्हॅल्यूज सापडल्या: {bad_formats}")

    bad_skip = df["skip_rate_pct"].dropna()
    out_of_range = bad_skip[(bad_skip < 0) | (bad_skip > 100)]
    if not out_of_range.empty:
        print(f"इशारा (Warning): {len(out_of_range)} ओळींमध्ये skip_rate_pct 0 ते 100 च्या बाहेर आहे.")

    out_dir = Path("outputs")
    out_dir.mkdir(exist_ok=True)
    out_path = out_dir / "posts_clean.csv"
    df.to_csv(out_path, index=False, encoding="utf-8")

    print(f"यशस्वी! स्वच्छ केलेला डेटा सेव्ह झाला: {out_path}")
    print(f"एकूण ओळी: {len(df)} | creator_B: {(df['creator']=='creator_B').sum()} | creator_A: {(df['creator']=='creator_A').sum()}")


if __name__ == "__main__":
    main()
