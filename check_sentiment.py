import os
import pandas as pd

def simple_relatability(text):
    t = str(text).lower()
    keywords = [
        "माझं", "माझी", "माझा", "मला", "आमचा", "आमच्या",
        "स्वतः", "बहीण", "आजी", "लग्न", "कठीण", "अनुभव",
        "आयुष्यात", "आयुष्यातून", "relate", "same", "me too",
        "lagn", "konach"
    ]
    for kw in keywords:
        if kw in t:
            return "relatable"
    return "neutral"

def main():
    path = "hand_labels.csv"
    if not os.path.exists(path):
        print("Error: hand_labels.csv सापडली नाही.")
        return

    df = pd.read_csv(path, encoding="utf-8-sig")
    if "comment_text" not in df.columns or "label" not in df.columns:
        print("Error: hand_labels.csv मध्ये 'comment_text' आणि 'label' कॉलम असणे आवश्यक आहे.")
        return

    df["label"] = df["label"].astype(str).str.strip().str.lower()
    df["predicted"] = df["comment_text"].apply(simple_relatability)

    total = len(df)
    matches = (df["label"] == df["predicted"]).sum()
    accuracy = (matches / total * 100) if total > 0 else 0

    print(f"=== F6: Sentiment / Relatability Check ===")
    print(f"एकूण तपासलेल्या कमेंट्स: {total}")
    print(f"जुळलेल्या (Matches): {matches}")
    print(f"अचूकता (Accuracy): {accuracy:.2f}%")

    os.makedirs("outputs", exist_ok=True)
    out_path = os.path.join("outputs", "sentiment_check.csv")
    df.to_csv(out_path, index=False, encoding="utf-8-sig")
    print(f"तपशीलवार निकाल सेव्ह केला: {out_path}")

    mismatches = df[df["label"] != df["predicted"]]
    if len(mismatches) > 0:
        print("\n--- न जुळलेल्या कमेंट्स (Mismatches) ---")
        for _, row in mismatches.iterrows():
            print(f"- Text: {row['comment_text']} | Hand: {row['label']} | Pred: {row['predicted']}")
    else:
        print("\nसर्व कमेंट्स अचूक जुळल्या आहेत!")

if __name__ == "__main__":
    main()
