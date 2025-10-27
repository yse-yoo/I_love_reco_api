## venv
```bash
python -m venv .venv
```

## pip install
```bash
pip install -r requirements.txt
```

## pip upgrade
```bash
python -m pip install --upgrade pip
```

## .env の作成
```env
GEMINI_MODEL_NAME=gemini-2.0-flash
GEMINI_API_KEY=
YOUTUBE_API_KEY=
GOOGLE_MAPS_API_KEY=
OPENWEATHER_API_KEY=
TMDB_API_KEY=
```

## サーバ起動
```bash
flask run --host=0.0.0.0 --reload
```

## 動作確認
http://127.0.0.1:5000/api/
