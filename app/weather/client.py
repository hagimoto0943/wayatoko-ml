"""
Open-Meteo API クライアント。

既存の weather/api_client.py を整理。
無料 API なのでキーは不要。レート制限に注意（1万回/日）。
"""

import requests

from app.weather.areas import AREA_COORDINATES


def fetch_weather(area_id: str) -> dict | None:
    """
    指定エリアの天気予報を Open-Meteo API から取得する。

    Returns:
        APIレスポンスの JSON dict。エラー時は None。
    """
    coords = AREA_COORDINATES.get(area_id)
    if coords is None:
        return None

    lat, lon = coords

    resp = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": lat,
            "longitude": lon,
            "hourly": "temperature_2m,precipitation_probability,rain,weathercode",
            "timezone": "Asia/Tokyo",
            "forecast_days": 2,  # 推論に必要な範囲だけ取得（節約）
        },
        timeout=10,
    )

    if resp.status_code != 200:
        return None

    return resp.json()
