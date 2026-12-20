import sys
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


def main():
    input_path = Path("outputs/posts_metrics.csv")
    if not input_path.exists():
        print("एरर: outputs/posts_metrics.csv सापडली नाही. कृपया आधी viral.py रन करा.")
        sys.exit(1)

    df = pd.read_csv(input_path)
    required = ["creator", "content_type", "topic", "format", "viral_score", "save_to_share"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        print("एरर: खालील आवश्यक कॉलम्स फाईलमध्ये नाहीत:", missing)
        sys.exit(1)

    charts_dir = Path("outputs/charts")
    charts_dir.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")

    topic_viral = df.groupby("topic", dropna=False)["viral_score"].mean().reset_index().dropna()
    if not topic_viral.empty:
        plt.figure(figsize=(8, 5))
        sns.barplot(data=topic_viral, x="topic", y="viral_score", palette="viridis")
        plt.title("Average Viral Score by Topic")
        plt.xlabel("Topic")
        plt.ylabel("Average Viral Score")
        plt.tight_layout()
        plt.savefig(charts_dir / "viral_by_topic.png", dpi=150)
        plt.close()

    topic_s2s = df.groupby("topic", dropna=False)["save_to_share"].mean().reset_index().dropna()
    if not topic_s2s.empty:
        plt.figure(figsize=(8, 5))
        sns.barplot(data=topic_s2s, x="topic", y="save_to_share", palette="magma")
        plt.title("Average Save-to-Share Ratio by Topic")
        plt.xlabel("Topic")
        plt.ylabel("Save-to-Share Ratio")
        plt.tight_layout()
        plt.savefig(charts_dir / "save_to_share_by_topic.png", dpi=150)
        plt.close()

    reels = df[(df["creator"] == "creator_B") & (df["content_type"] == "Reel")]
    fmt_viral = reels.groupby("format", dropna=False)["viral_score"].mean().reset_index().dropna()
    if not fmt_viral.empty:
        plt.figure(figsize=(8, 5))
        sns.barplot(data=fmt_viral, x="format", y="viral_score", palette="coolwarm")
        plt.title("Average Viral Score by Format (creator_B Reels)")
        plt.xlabel("Format")
        plt.ylabel("Average Viral Score")
        plt.tight_layout()
        plt.savefig(charts_dir / "viral_by_format_reels.png", dpi=150)
        plt.close()

    print(f"यशस्वी! चार्ट्स सेव्ह झाले आहेत: {charts_dir}")
    for p in sorted(charts_dir.glob("*.png")):
        print(f"- {p}")


if __name__ == "__main__":
    main()
