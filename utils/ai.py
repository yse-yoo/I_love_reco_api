import os
import requests
import re

from utils.youtube import search_youtube_first_video
from utils.tmdb import search_movie_tmdb
from utils.weather import get_weather

GEMINI_MODEL_NAME = os.getenv("GEMINI_MODEL_NAME", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")


# ==============================
# Gemini へ問い合わせ
# ==============================
def call_gemini_api(prompt: str) -> str:
    """
    Gemini GenerateContent API を叩いて生テキストを返す。
    API未設定の場合は fallback テキスト。
    """
    # 開発モード: APIキー未設定
    if not GEMINI_MODEL_NAME or not GEMINI_API_KEY:
        return (
            "（開発モード/ダミー応答）\n"
            "🎵 Pretender - 前向きになる\n"
            "🎬 君の名は。 - エモい\n"
            "🍽️ 親子丼 - たんぱく質が豊富"
        )

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL_NAME}:generateContent?key={GEMINI_API_KEY}"
    headers = {"Content-Type": "application/json"}
    data = {"contents": [{"parts": [{"text": prompt}]}]}

    try:
        response = requests.post(url, headers=headers, json=data, timeout=30)
        response.raise_for_status()
        result = response.json()
        return result["candidates"][0]["content"]["parts"][0]["text"]

    except (requests.exceptions.RequestException, KeyError, IndexError) as e:
        return f"AI通信エラー: {e}"
    except Exception as e:
        return f"AI応答処理中の予期せぬエラー: {e}"


# ==============================
# プロンプト生成
# ==============================
def build_prompt(mood: str, mbti: str, city: str, weather: str, temp: float, mode: str) -> str:
    mbti_text = (
        f" ユーザーのMBTIタイプは {mbti} です。MBTIの傾向も考慮して、"
        if mbti and mbti.lower() != "わからない"
        else ""
    )

    weather_text = (
        f" 現在の天気は「{weather}」、気温は{temp}℃です。天気や気温も考慮して、"
        if weather and temp is not None
        else ""
    )

    prompts = {
        "playlist": f"{mbti_text}{weather_text}今の気分は「{mood}」。この気分にぴったりの日本の曲を10曲、1行ずつ「🎵 曲名 - 理由」で出力してください。",
        "movie": f"{mbti_text}{weather_text}今の気分は「{mood}」。この気分に合う映画（邦画・洋画mix）を5つ、1行ずつ「🎬 映画名 - 理由」で出力してください。",
        "food": (
            f"{mbti_text}{weather_text}今の気分は「{mood}」。"
            "料理・外食・コンビニ商品から5つ提案してください。"
            "形式は「🍽️ 食事名 - 理由 - 主な栄養素」でお願いします。"
        ),
        "normal": (
            f"{mbti_text}{weather_text}今の気分は「{mood}」。"
            "曲3つ、映画3つ、食事3つをそれぞれ1行ずつ理由付きで出力してください。"
        ),
    }

    return prompts.get(mode, prompts["normal"])


# ==============================
# 結果パース
# ==============================
def enrich_ai_text(raw_text: str) -> tuple[str, list, list, list]:
    enriched_text = raw_text

    # --- 曲リンク埋め込み ---
    songs = re.findall(r"🎵\s*(.+?)\s*-", raw_text)
    for s in songs:
        url = search_youtube_first_video(s)
        enriched_text = re.sub(
            rf"(🎵\s*){re.escape(s)}(\s*-)",
            f"\\1<a href='{url}' target='_blank' rel='noopener'>{s}</a>\\2",
            enriched_text,
            count=1,
        )

    # --- 食事 ---
    foods = re.findall(r"🍽️\s*(.+?)\s*-", enriched_text)

    # --- 映画 ---
    movies = []
    movie_titles = re.findall(r"🎬\s*(.+?)\s*-\s*.+", raw_text)
    for t in movie_titles:
        info = search_movie_tmdb(t)
        if info:
            movies.append(info)

    return enriched_text, songs, foods, movies


# ==============================
# 全体統合API
# ==============================
def generate_ai_result(mood: str, mbti: str = None, city: str = "Tokyo", mode: str = "normal"):
    """
    AI結果を1関数でまとめて返す
    """

    # 天気取得
    weather, temp = get_weather(city)

    # プロンプト生成
    prompt = build_prompt(mood, mbti, city, weather, temp, mode)

    # Gemini呼び出し
    raw = call_gemini_api(prompt)

    # エラー文そのまま返す（E2Eでわかりやすい）
    if raw.startswith("AI通信エラー") or raw.startswith("AI応答処理中の予期せぬエラー"):
        return {
            "reply": raw,
            "songs": [],
            "foods": [],
            "movies": [],
        }

    # パース & enrich
    enriched, songs, foods, movies = enrich_ai_text(raw)

    return {
        "reply": enriched,
        "songs": [{"title": s, "youtube": search_youtube_first_video(s)} for s in songs],
        "foods": [{"name": f} for f in foods],
        "movies": movies,
    }