"""
天気キャッシュの定期更新スケジューラ。

全エリアの天気を Open-Meteo API から取得し、Redis に書き込む。
Railway 上では cron job として実行するか、
常駐プロセスとして動かす。
"""

import time
from datetime import datetime

from app.config import settings
from app.weather.areas import AREA_COORDINATES, AREA_NAMES
from app.weather.client import fetch_weather
from app.weather.cache import save_weather_to_cache


def update_all_areas() -> int:
    """
    全エリアの天気データを取得して Redis に保存する。

    Returns:
        正常に更新できたエリア数
    """
    updated = 0

    for area_id in AREA_COORDINATES:
        raw = fetch_weather(area_id)
        if raw is None or "hourly" not in raw:
            print(f"[WARN] {AREA_NAMES.get(area_id, area_id)}: 取得失敗")
            continue

        hourly = raw["hourly"]
        times = hourly["time"]
        temps = hourly["temperature_2m"]
        rains = hourly["rain"]
        probs = hourly["precipitation_probability"]

        for i, t_str in enumerate(times):
            dt = datetime.fromisoformat(t_str)
            data = {
                "temp": temps[i],
                "rain_mm": rains[i],
                "precip_prob": probs[i],
                "is_rainy": 1 if rains[i] >= 1.0 else 0,
            }
            save_weather_to_cache(area_id, dt, data)

        updated += 1

    return updated


def run_loop() -> None:
    """指定間隔で天気更新を繰り返す常駐ループ。"""
    interval = settings.weather_update_interval_min * 60

    while True:
        print(f"[{datetime.now().isoformat()}] Updating weather cache...")
        count = update_all_areas()
        print(f"Updated {count}/{len(AREA_COORDINATES)} areas")
        time.sleep(interval)
