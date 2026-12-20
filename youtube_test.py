import os
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# इथे फक्त एका व्हिडिओचा 11 अक्षरांचा video_id टाक (पूर्ण URL नको)
VIDEO_ID = "tp621_NRNmA"

def main():
    api_key = os.environ.get("YOUTUBE_API_KEY")
    if not api_key:
        print("Error: YOUTUBE_API_KEY environment variable सेट केलेला नाही.")
        return

    if not VIDEO_ID or VIDEO_ID == "तुमचा_video_id_इथे":
        print("Error: VIDEO_ID मध्ये एका व्हिडिओचा खरा 11 अक्षरांचा ID टाक.")
        return

    try:
        youtube = build("youtube", "v3", developerKey=api_key)
        request = youtube.videos().list(
            part="statistics",
            id=VIDEO_ID
        )
        response = request.execute()
    except HttpError as e:
        print(f"API Error आला: status={e.resp.status}. key किंवा quota तपास.")
        return
    except Exception as e:
        print(f"अपेक्षित नसलेला Error आला: {e}")
        return

    items = response.get("items", [])
    if not items:
        print("व्हिडिओ सापडला नाही (ID चुकीचा असू शकतो किंवा व्हिडिओ private/deleted असू शकतो).")
        return

    stats = items[0].get("statistics", {})
    view_count = stats.get("viewCount")
    if view_count is None:
        print("viewCount: unknown")
    else:
        print(f"viewCount: {view_count}")

if __name__ == "__main__":
    main()