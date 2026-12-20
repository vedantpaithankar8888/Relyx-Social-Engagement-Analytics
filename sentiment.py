import re
import sys
from pathlib import Path
import pandas as pd
import nltk
from nltk.corpus import stopwords
from textblob import TextBlob

RELATABLE_TRIGGERS = [
    "same", "this is me", "felt this", "literally me", "so true", "relatable",
    "me too", "us bro", "story of my life", "why is this me",
    "अगदी माझ्यासारखं", "मला पण असंच", "माझ्यासारखंच", "खूप रिलेटेबल", "बरोबर आहे",
    "khup relatable", "ekdum same", "majhi pn", "mala pan asach", "same bro",
    "apna hi scene", "dil ki baat"
]


def mask_long_digits(text):
    return re.sub(r"\d{10,}", "[MASKED_NUMBER]", str(text))


def is_ascii_english(text):
    try:
        str(text).encode("ascii")
        return True
    except UnicodeEncodeError:
        return False


def tag_comment(text, stop_words):
    clean_text = str(text).strip().lower()

    for phrase in RELATABLE_TRIGGERS:
        if phrase in clean_text:
            return "Relatable"

    if is_ascii_english(clean_text):
        try:
            tokens = nltk.word_tokenize(clean_text)
            filtered = [w for w in tokens if w.isalpha() and w not in stop_words]
            if filtered:
                polarity = TextBlob(" ".join(filtered)).sentiment.polarity
                if polarity <= -0.35 or polarity >= 0.55:
                    return "Relatable"
        except Exception:
            pass

    return "Neutral"


def main():
    if Path("comments.csv").exists():
        input_path = Path("comments.csv")
    elif Path("test_comments.csv").exists():
        input_path = Path("test_comments.csv")
        print("सूचना: comments.csv सापडली नाही, म्हणून test_comments.csv (SYNTHETIC) वापरत आहोत.")
    else:
        print("एरर: comments.csv किंवा test_comments.csv फाईल सापडली नाही.")
        sys.exit(1)

    df = pd.read_csv(input_path)
    required = ["post_id", "comment_text"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        print("एरर: खालील आवश्यक कॉलम्स फाईलमध्ये नाहीत:", missing)
        sys.exit(1)

    try:
        stop_words = set(stopwords.words("english"))
    except LookupError:
        stop_words = set()

    df["comment_text"] = df["comment_text"].fillna("").apply(mask_long_digits)
    df["relatable"] = df["comment_text"].apply(lambda x: tag_comment(x, stop_words))

    out_dir = Path("outputs")
    out_dir.mkdir(exist_ok=True)
    df.to_csv(out_dir / "comments_tagged.csv", index=False, encoding="utf-8")

    grouped = df.groupby("post_id")["relatable"].agg(
        total_comments="count",
        relatable_comments=lambda s: (s == "Relatable").sum()
    ).reset_index()
    grouped["relatability_pct"] = (grouped["relatable_comments"] / grouped["total_comments"] * 100).round(2)
    grouped.to_csv(out_dir / "relatability_by_post.csv", index=False, encoding="utf-8")

    rel_count = (df["relatable"] == "Relatable").sum()
    neu_count = (df["relatable"] == "Neutral").sum()
    print(f"यशस्वी! कमेंट्स टॅग करून सेव्ह झाल्या: outputs/comments_tagged.csv")
    print(f"एकूण कमेंट्स: {len(df)} | Relatable: {rel_count} | Neutral: {neu_count}")
    print(f"पोस्टनुसार सारांश सेव्ह झाला: outputs/relatability_by_post.csv")


if __name__ == "__main__":
    main()
