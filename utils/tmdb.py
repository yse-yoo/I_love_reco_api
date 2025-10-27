import os
import requests

TMDB_API_KEY = os.getenv("TMDB_API_KEY")


def search_movie_tmdb(title: str) -> dict | None:
    """
    TMDBで映画タイトルを検索し、最初の結果情報を返す。

    Parameters:
        title (str): 映画タイトル

    Returns:
        dict | None:
            {
                "title": str,
                "overview": str,
                "release_date": str,
                "poster_path": str | None,
                "tmdb_url": str
            }
            or None (見つからなければ)
    """

    if not TMDB_API_KEY:
        print("[TMDB] APIキー未設定")
        return None

    url = "https://api.themoviedb.org/3/search/movie"
    params = {
        "api_key": TMDB_API_KEY,
        "query": title,
        "language": "ja-JP",      # 🎌 日本語優先
        "include_adult": False,   # 🔞 成人指定排除
    }

    try:
        res = requests.get(url, params=params, timeout=15)
        res.raise_for_status()
        data = res.json()

        results = data.get("results")
        if not results:
            return None

        movie = results[0]

        # ポスター画像（存在しない可能性有）
        poster = movie.get("poster_path")
        poster_url = f"https://image.tmdb.org/t/p/w300{poster}" if poster else None

        return {
            "title": movie.get("title"),
            "overview": movie.get("overview"),
            "release_date": movie.get("release_date"),
            "poster_path": poster_url,
            "tmdb_url": f"https://www.themoviedb.org/movie/{movie.get('id')}",
        }

    except requests.exceptions.RequestException as e:
        print(f"[TMDB] HTTPエラー: {e}")
    except Exception as e:
        print(f"[TMDB] 予期せぬエラー: {e}")

    return None