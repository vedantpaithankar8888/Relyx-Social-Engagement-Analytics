import os
import pandas as pd

path = "outputs/viral_posts.csv" if os.path.exists("outputs/viral_posts.csv") else "posts.csv"
df = pd.read_csv("outputs/posts_metrics.csv", encoding="utf-8-sig")

if "creator" in df.columns:
    df = df[df["creator"] == "creator_B"].copy()

if "viral_score" not in df.columns:
    views = df["views"].replace(0, pd.NA)
    df["viral_score"] = ((df["shares"].fillna(0) * 2 + df["saves"].fillna(0) * 1.5) / views).fillna(0)

def get_time_slot(t):
    try:
        return "Day (before 18:00)" if int(str(t).split(":")[0]) < 18 else "Night (18:00+)"
    except Exception:
        return "Day (before 18:00)"

df["time_slot"] = df["post_time"].apply(get_time_slot) if "post_time" in df.columns else "Day (before 18:00)"
df["cap_len"] = df["caption_words"].apply(lambda w: "Short" if float(w) <= 15 else "Long") if "caption_words" in df.columns else "Short"

overall_avg = df["viral_score"].mean()

def avg_for(col, val):
    if col in df.columns:
        sub = df[df[col].astype(str).str.strip().str.lower() == str(val).strip().lower()]
        if len(sub) > 0:
            return sub["viral_score"].mean(), len(sub)
    return overall_avg, 0

print("\n--- Reel Virality Estimator (Heuristic Baseline) ---")
print(f"Available Topics: {sorted(df['topic'].dropna().unique().tolist())}")
print(f"Available Hooks : {sorted(df['hook'].dropna().unique().tolist()) if 'hook' in df.columns else ['Visual', 'Text']}")

topic = input("\n1. Topic (e.g., Fashion, Wedding, Devotional): ").strip()
hook = input("2. Hook (e.g., Visual, Text): ").strip()
time_in = input("3. Posting Time (Day / Night): ").strip().lower()
time_slot = "Day (before 18:00)" if "day" in time_in else "Night (18:00+)"
cap_in = input("4. Caption Length (Short / Long): ").strip().lower()
cap_len = "Short" if "short" in cap_in else "Long"

t_score, t_n = avg_for("topic", topic)
h_score, h_n = avg_for("hook", hook)
tm_score, tm_n = avg_for("time_slot", time_slot)
c_score, c_n = avg_for("cap_len", cap_len)

predicted_score = (0.40 * t_score) + (0.25 * h_score) + (0.20 * tm_score) + (0.15 * c_score)
ratio = predicted_score / overall_avg if overall_avg > 0 else 1.0

if ratio >= 1.25:
    label = "HIGH"
elif ratio >= 0.85:
    label = "MEDIUM"
else:
    label = "LOW"

print(f"\nPredicted Viral Score : {predicted_score:.4f} (Baseline Avg: {overall_avg:.4f})")
print(f"Virality Potential    : {label}")
print(f"Feature Breakdown     : Topic({t_n})={t_score:.4f} | Hook({h_n})={h_score:.4f} | Time({tm_n})={tm_score:.4f} | Caption({c_n})={c_score:.4f}")
