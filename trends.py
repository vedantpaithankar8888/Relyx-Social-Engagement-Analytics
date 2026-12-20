import sys
from pathlib import Path
from pytrends.request import TrendReq


def main():
    topics = ["Social Anxiety", "Dating", "Exam Stress"]
    out_dir = Path("outputs")
    out_dir.mkdir(exist_ok=True)
    out_path = out_dir / "trends.csv"

    print(f"Google Trends डेटा मिळवत आहोत: {topics} (India, मागील 12 महिने)...")
    try:
        pytrends = TrendReq(hl="en-US", tz=330)
        pytrends.build_payload(topics, cat=0, timeframe="today 12-m", geo="IN")
        df = pytrends.interest_over_time()

        if df is None or df.empty:
            print("सूचना: Google Trends कडून डेटा मिळाला नाही (empty response).")
            sys.exit(0)

        if "isPartial" in df.columns:
            df = df.drop(columns=["isPartial"])

        df.to_csv(out_path, encoding="utf-8")
        print(f"यशस्वी! ट्रेंड डेटा सेव्ह झाला: {out_path}")
        print(f"एकूण आठवडे (rows): {len(df)}")
        print("\nशेवटच्या 5 आठवड्यांची सरासरी / आकडे:")
        print(df.tail(5))

    except Exception as e:
        err_msg = str(e)
        if "429" in err_msg or "TooManyRequests" in err_msg:
            print("एरर (Rate Limit 429): Google Trends ने तात्पुरती मर्यादा घातली आहे. कृपया थोड्या वेळाने पुन्हा प्रयत्न करा.")
        else:
            print(f"एरर: ट्रेंड डेटा मिळवता आला नाही. कारण: {err_msg}")
        sys.exit(0)


if __name__ == "__main__":
    main()
