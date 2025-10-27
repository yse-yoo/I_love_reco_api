import os
import requests

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

def search_youtube_first_video(query: str) -> str:
    """
    YouTube検索で最初に見つかった動画URLを返す。
    API未設定時は '#' を返す。

    Parameters:
        query (str): 検索キーワード

    Returns:
        str: 動画URL or '#'
    """

    # APIキーが未設定の場合は無効化
    if not YOUTUBE_API_KEY or YOUTUBE_API_KEY == "YOUR_YOUTUBE_API_KEY":
        return "#"

    url = "https://www.googleapis.com/youtube/v3/search"
    params = {
        "part": "snippet",
        "q": query,
        "type": "video",
        "maxResults": 5,
        "key": YOUTUBE_API_KEY,
        "regionCode": "JP",
        "relevanceLanguage": "ja",
        "order": "relevance",
    }

    try:
        res = requests.get(url, params=params, timeout=15)
        res.raise_for_status()
        data = res.json()

        for item in data.get("items", []):
            vid = item.get("id", {}).get("videoId")
            if vid:
                return f"https://www.youtube.com/watch?v={vid}"

    except requests.exceptions.RequestException as e:
        print(f"[YouTube] HTTPエラー: {e}")
    except Exception as e:
        print(f"[YouTube] 予期せぬエラー: {e}")

    return "#"