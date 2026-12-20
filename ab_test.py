import sys
from pathlib import Path
import pandas as pd
from scipy import stats


def run_ttest(df, col, group_a_val, group_b_val, metric="viral_score", label=""):
    g1 = df[df[col] == group_a_val][metric].dropna()
    g2 = df[df[col] == group_b_val][metric].dropna()

    print(f"\n--- A/B Test: {label} ({group_a_val} vs {group_b_val}) | Metric: {metric} ---")
    print(f"{group_a_val}: count={len(g1)}, mean={g1.mean():.4f}" if len(g1) > 0 else f"{group_a_val}: count=0")
    print(f"{group_b_val}: count={len(g2)}, mean={g2.mean():.4f}" if len(g2) > 0 else f"{group_b_val}: count=0")

    if len(g1) < 2 or len(g2) < 2:
        print("निकाल: t-test करण्यासाठी प्रत्येक गटात किमान 2 पोस्ट आवश्यक आहेत.")
        return

    t_stat, p_val = stats.ttest_ind(g1, g2, equal_var=False)
    print(f"t-stat = {t_stat:.4f} | p-value = {p_val:.4f}")

    if p_val < 0.05:
        print("अर्थ (Marathi): p < 0.05 असल्यामुळे हा फरक योगायोगाने (chance) असण्याची शक्यता कमी आहे.")
    else:
        print("अर्थ (Marathi): p >= 0.05 असल्यामुळे हा फरक योगायोगाने (chance) असू शकतो.")

    if len(g1) < 5 or len(g2) < 5:
        print("इशारा (Sample-size warning): एका गटात 5 पेक्षा कमी पोस्ट आहेत, त्यामुळे हा निकाल विश्वासार्ह (reliable) नाही.")


def main():
    input_path = Path("outputs/posts_metrics.csv")
    if not input_path.exists():
        print("एरर: outputs/posts_metrics.csv सापडली नाही. कृपया आधी viral.py रन करा.")
        sys.exit(1)

    df = pd.read_csv(input_path)
    required = ["creator", "content_type", "format", "hook", "post_time", "viral_score"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        print("एरर: खालील आवश्यक कॉलम्स फाईलमध्ये नाहीत:", missing)
        sys.exit(1)

    reels = df[(df["creator"] == "creator_B") & (df["content_type"] == "Reel")].copy()
    print(f"एकूण तपासलेले creator_B Reels: {len(reels)}")
    print("सूचना: फक्त 12-13 Reels चा डेटा असल्यामुळे बहुतेक सांख्यिकीय निकाल कमजोर (weak) असतील.")

    fmt_df = reels[reels["format"].isin(["Short", "Long"])]
    run_ttest(fmt_df, "format", "Short", "Long", metric="viral_score", label="Format (Short vs Long)")

    hook_df = reels[reels["hook"].isin(["Visual", "Text"])]
    run_ttest(hook_df, "hook", "Visual", "Text", metric="viral_score", label="Hook (Visual vs Text)")

    def bucket_time(t):
        try:
            hour = int(str(t).split(":")[0])
            return "Day" if hour < 18 else "Evening_Night"
        except Exception:
            return "unknown"

    reels["time_group"] = reels["post_time"].apply(bucket_time)
    time_df = reels[reels["time_group"].isin(["Day", "Evening_Night"])]
    run_ttest(time_df, "time_group", "Day", "Evening_Night", metric="viral_score", label="Posting Time")


if __name__ == "__main__":
    main()
