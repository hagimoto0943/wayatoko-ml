"""
Redis への天気データ読み書き。

キー設計:
  weather:{area_id}:{YYYYMMDDHH}
  例: weather:shibuya_ku:2026030414

値: JSON 文字列
  {"temp": 15.2, "rain_mm": 0.0, "precip_prob": 10, "is_rainy": 0}

TTL: 3時間（天気バッチが 10〜30分ごとに上書きするので、
     バッチが止まっても古すぎるデータは自動で消える）
"""

import json
from datetime import datetime

from app.redis_client import get_redis

TTL_SECONDS = 3 * 60 * 60  # 3時間


def _make_key(area_id: str, dt: datetime) -> str:
    return f"weather:{area_id}:{dt.strftime('%Y%m%d%H')}"


def save_weather_to_cache(area_id: str, dt: datetime, data: dict) -> None:
    """天気データを Redis に保存する。"""
    r = get_redis()
    key = _make_key(area_id, dt)
    r.setex(key, TTL_SECONDS, json.dumps(data))


def get_weather_from_cache(area_id: str, dt: datetime) -> dict | None:
    """
    Redis から天気データを取得する。

    Returns:
        天気データの dict。キーが存在しない場合は None。
    """
    r = get_redis()
    key = _make_key(area_id, dt)
    raw = r.get(key)
    if raw is None:
        return None
    return json.loads(raw)
