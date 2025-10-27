import os
import requests

GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")


def search_restaurants(lat: str, lon: str, food: str, radius: int = 1500):
    """
    Google Places API を利用して、周辺の飲食店を検索する。
    APIキーが未設定の場合はエラーを返す。

    Parameters:
        lat (str) : 緯度
        lon (str) : 経度
        food (str): キーワード（例：ラーメン）
        radius (int): 検索半径(メートル)

    Returns:
        dict:
            {
                "restaurants": [
                    {
                        "name": str,
                        "vicinity": str,
                        "rating": float | "N/A",
                        "place_id": str,
                        "url": str
                    }, ...
                ]
            }
    """

    if not GOOGLE_MAPS_API_KEY or GOOGLE_MAPS_API_KEY.strip() == "YOUR_GOOGLE_MAPS_API_KEY":
        return {"error": "Google Maps APIキーが設定されていません"}

    url = "https://maps.googleapis.com/maps/api/place/nearbysearch/json"

    params = {
        "location": f"{lat},{lon}",
        "radius": radius,
        "keyword": food,
        "language": "ja",
        "key": GOOGLE_MAPS_API_KEY.strip(),
    }

    try:
        res = requests.get(url, params=params, timeout=20)
        res.raise_for_status()
        data = res.json()

        results = []
        for place in data.get("results", []):
            map_url = (
                "https://www.google.com/maps/search/?api=1&query="
                f"{requests.utils.quote(place.get('name', ''))}"
                f"&query_place_id={place.get('place_id', '')}"
            )

            results.append({
                "name": place.get("name"),
                "vicinity": place.get("vicinity"),
                "rating": place.get("rating", "N/A"),
                "place_id": place.get("place_id"),
                "url": map_url
            })

        return {"restaurants": results}

    except requests.exceptions.RequestException as e:
        # ネットワークエラー
        return {"error": f"レストラン検索APIエラー: {e}"}

    except Exception as e:
        # JSONやKeyErrorなど
        return {"error": f"レストラン検索中の予期せぬエラー: {e}"}