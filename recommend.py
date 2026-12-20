import sys
from pathlib import Path
import pandas as pd


def best_value(df, col, metric="viral_score"):
    sub = df.dropna(subset=[col, metric])
    sub = sub[sub[col].astype(str) != "unknown"]
    if sub.empty:
        return "unknown", None
    grouped = sub.groupby(col)[metric].mean().sort_values(ascending=False)
    return str(grouped.index[0]), float(grouped.iloc[0])


def main():
    input_path = Path("outputs/posts_metrics.csv")
    if not input_path.exists():
        print("एरर: outputs/posts_metrics.csv सापडली नाही. कृपया आधी viral.py रन करा.")
        sys.exit(1)

    df = pd.read_csv(input_path)
    required = ["creator", "content_type", "topic", "format", "hook", "post_time", "caption_words", "viral_score"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        print("एरर: खालील आवश्यक कॉलम्स फाईलमध्ये नाहीत:", missing)
        sys.exit(1)

    reels = df[(df["creator"] == "creator_B") & (df["content_type"] == "Reel")].copy()
    if reels.empty:
        print("एरर: creator_B चे Reels डेटा मध्ये सापडले नाहीत.")
        sys.exit(1)

    reels["caption_words"] = pd.to_numeric(reels["caption_words"], errors="coerce")
    reels["caption_length"] = reels["caption_words"].apply(
        lambda w: "Short" if pd.notna(w) and w <= 20 else ("Long" if pd.notna(w) else "unknown")
    )

    def bucket_time(t):
        try:
            hour = int(str(t).split(":")[0])
            return "Day (before 18:00)" if hour < 18 else "Evening/Night (18:00+)"
        except Exception:
            return "unknown"

    reels["time_group"] = reels["post_time"].apply(bucket_time)

    best_topic, t_score = best_value(reels, "topic")
    fmt_df = reels[reels["format"].isin(["Short", "Long"])]
    best_fmt, f_score = best_value(fmt_df, "format")
    best_hook, h_score = best_value(reels, "hook")
    best_time, tm_score = best_value(reels, "time_group")
    best_cap, c_score = best_value(reels, "caption_length")

    print("\n=== पुढील आठवड्यासाठी शिफारस (Recommendation) ===")
    print(f"- Best Topic: {best_topic} (avg viral_score: {t_score:.4f})" if t_score else f"- Best Topic: {best_topic}")
    print(f"- Best Format: {best_fmt} [pending teacher approval] (avg viral_score: {f_score:.4f})" if f_score else f"- Best Format: {best_fmt} [pending teacher approval]")
    print(f"- Best Hook: {best_hook} (avg viral_score: {h_score:.4f})" if h_score else f"- Best Hook: {best_hook}")
    print(f"- Best Posting Time: {best_time} (avg viral_score: {tm_score:.4f})" if tm_score else f"- Best Posting Time: {best_time}")
    print(f"- Best Caption Length: {best_cap} (avg viral_score: {c_score:.4f})" if c_score else f"- Best Caption Length: {best_cap}")

    print("\nMarathi:")
    print(
        f"पुढील आठवड्यात '{best_topic}' विषयावर, '{best_fmt}' फॉरमॅटमध्ये (pending teacher approval), "
        f"'{best_hook}' हूक वापरून, '{best_cap}' कॅप्शनसह '{best_time}' च्या दरम्यान Reel पोस्ट करा."
    )
    print("\nEnglish:")
    print(
        f"Next week, post a {best_fmt} Reel (pending teacher approval) on '{best_topic}' using a '{best_hook}' hook "
        f"and a {best_cap} caption during {best_time}."
    )
    print("\nटीप: हा सध्याचा निकाल SYNTHETIC टेस्ट डेटा किंवा मोजक्या Reels वर आधारित आहे.")


if __name__ == "__main__":
    main()
