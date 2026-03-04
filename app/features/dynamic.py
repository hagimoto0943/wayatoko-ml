"""
動的特徴量（天気）。

Redis から天気キャッシュを取得して特徴量に変換する。
天気バッチ（app/weather/）が 10〜30分ごとに Redis を更新しているので、
ここでは読み取るだけ。
"""

from datetime import datetime

from app.weather.cache import get_weather_from_cache


def get_dynamic_features(area_id: str, dt: datetime) -> list[float]:
    """
    area_id + datetime に対応する天気特徴量を返す。

    Redis にデータがない場合はデフォルト値（晴れ・20度・降水なし）を返す。
    """
    weather = get_weather_from_cache(area_id, dt)

    if weather is None:
        return [20.0, 0.0, 0.0, 0]  # デフォルト: 晴れ

    return [
        weather["temp"],           # 気温
        weather["rain_mm"],        # 降水量 (mm)
        weather["precip_prob"],    # 降水確率 (%)
        weather["is_rainy"],       # 雨フラグ (0 or 1)
    ]
