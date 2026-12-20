import csv
import os
import re
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

CREATOR_LABEL = "youtube_creator_A"
OUTPUT_FILE = os.path.join("outputs", "youtube_videos.csv")
BATCH_SIZE = 50
DEFAULT_NOTE = "No direct comparison with Instagram"

VIDEO_IDS = [
    "tp621_NRNmA",
    "A_9zmyo5Bwg",
    "mtoUjlsXwwY",
    "hl7PJ0yUeDg",
    "fGwQOKn6M_E",
    "UA1PaFFZXhs",
    "ix3Pd93fQRw",
    "RfoCuO3-wlM",
    "ZnXRz78d5-w",
    "70IlZcUpxL8",
    "vbO4IUq8j2k",
    "UkLl4K_pmTU",
    "cM6ZhbZoOGg",
    "otawyZaOxvs",
    "4DQngxdQR-I",
    "ZfXWAaesRd0",
    "vzVZX7MlBuw",
    "nkq_edJZFW0",
    "dS8C_vCoCwg",
    "dD_fdZjIkuM",
    "-rth6ia5zQg",
    "4nhmxM8f_po",
]
COLUMNS = [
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

DURATION_PATTERN = re.compile(
    r"^P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?$"
)


def parse_duration(iso_str):
    if not iso_str:
        return "unknown"
    match = DURATION_PATTERN.match(iso_str.strip())
    if not match:
        return "unknown"
    days, hours, minutes, seconds = match.groups()
    if not any((days, hours, minutes, seconds)):
        return "unknown"
    return (
        int(days or 0) * 86400
        + int(hours or 0) * 3600
        + int(minutes or 0) * 60
        + int(seconds or 0)
    )


def get_format(duration_sec):
    if not isinstance(duration_sec, int) or duration_sec <= 0:
        return "unknown"
    if duration_sec <= 30:
        return "Short"
    if duration_sec <= 59:
        return "Medium"
    return "Long"

def to_int(val):
    if val is None or val == "":
        return "unknown"
    try:
        return int(val)
    except (ValueError, TypeError):
        return "unknown"


def calc_likes_per_view(likes, views):
    if isinstance(likes, int) and isinstance(views, int) and views > 0:
        return round(likes / views, 6)
    return "unknown"


def unknown_row(video_id, reason):
    return {
        "platform": "youtube",
        "video_id": video_id,
        "creator_label": CREATOR_LABEL,
        "published_date": "unknown",
        "duration_sec": "unknown",
        "format": "unknown",
        "views": "unknown",
        "likes": "unknown",
        "comments": "unknown",
        "shares": "unknown",
        "saves": "unknown",
        "avg_watch_time_sec": "unknown",
        "likes_per_view": "unknown",
        "notes": f"{DEFAULT_NOTE}; {reason}",
    }


def get_error_reason(err):
    status = getattr(err.resp, "status", "unknown")
    body = ""
    try:
        body = err.content.decode("utf-8", errors="ignore").lower()
    except Exception:
        body = str(err).lower()

    if "quotaexceeded" in body or "quota" in body:
        return "Quota exceeded", "quota_exceeded"
    if "keyinvalid" in body or "api key not valid" in body:
        return "Invalid API key", "invalid_api_key"
    return f"API error (HTTP {status})", f"http_error_{status}"


def main():
    api_key = os.environ.get("YOUTUBE_API_KEY")
    if not api_key:
        print("YOUTUBE_API_KEY is not set.")
        return

    ids = list(dict.fromkeys(v.strip() for v in VIDEO_IDS if v.strip()))
    if not ids:
        print("No video IDs provided.")
        return

    yt = build("youtube", "v3", developerKey=api_key)
    rows = []

    for i in range(0, len(ids), BATCH_SIZE):
        batch = ids[i : i + BATCH_SIZE]
        try:
            res = yt.videos().list(
                part="snippet,contentDetails,statistics",
                id=",".join(batch),
            ).execute()
        except HttpError as err:
            msg, tag = get_error_reason(err)
            print(f"Batch {i + 1}-{i + len(batch)} failed: {msg}")
            rows.extend(unknown_row(vid, tag) for vid in batch)
            continue
        except Exception as err:
            print(f"Batch {i + 1}-{i + len(batch)} failed: {err}")
            rows.extend(unknown_row(vid, "request_failed") for vid in batch)
            continue

        items_by_id = {item.get("id"): item for item in res.get("items", [])}

        for vid in batch:
            item = items_by_id.get(vid)
            if not item:
                print(f"Missing video (private, deleted, or bad ID): {vid}")
                rows.append(unknown_row(vid, "missing_or_private"))
                continue

            snippet = item.get("snippet", {})
            details = item.get("contentDetails", {})
            stats = item.get("statistics", {})

            pub = snippet.get("publishedAt")
            pub_date = pub[:10] if isinstance(pub, str) and len(pub) >= 10 else "unknown"

            duration_sec = parse_duration(details.get("duration"))
            views = to_int(stats.get("viewCount"))
            likes = to_int(stats.get("likeCount"))
            comments = to_int(stats.get("commentCount"))

            rows.append({
                "platform": "youtube",
                "video_id": vid,
                "creator_label": CREATOR_LABEL,
                "published_date": pub_date,
                "duration_sec": duration_sec,
                "format": get_format(duration_sec),
                "views": views,
                "likes": likes,
                "comments": comments,
                "shares": "unknown",
                "saves": "unknown",
                "avg_watch_time_sec": "unknown",
                "likes_per_view": calc_likes_per_view(likes, views),
                "notes": DEFAULT_NOTE,
            })

    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Saved {len(rows)} rows to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()