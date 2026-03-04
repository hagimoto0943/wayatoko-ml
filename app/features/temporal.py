"""
時間系特徴量（リクエスト時に計算）。

- 時間帯スロット（ランチ・ディナー等）
- 曜日
- 祝日フラグ
- イベントフラグ
"""

from datetime import datetime


# 日本の祝日（2026年）
# TODO: holidays ライブラリで動的に取得するか、年次更新
HOLIDAYS_2026 = {
    (1, 1), (1, 12), (2, 11), (2, 23), (3, 20),
    (4, 29), (5, 3), (5, 4), (5, 5), (5, 6),
    (7, 20), (8, 11), (9, 21), (9, 22), (9, 23),
    (10, 12), (11, 3), (11, 23), (12, 23),
}


def get_temporal_features(dt: datetime) -> list[float]:
    """
    datetime から時間系特徴量を計算して返す。
    """
    hour = dt.hour
    day_of_week = dt.weekday()  # 0=月 6=日

    # 時間帯スロット（one-hot）
    is_lunch = 1.0 if 11 <= hour <= 14 else 0.0
    is_dinner = 1.0 if 17 <= hour <= 21 else 0.0
    is_late_night = 1.0 if 22 <= hour or hour <= 2 else 0.0

    # 曜日（週末フラグ）
    is_weekend = 1.0 if day_of_week >= 5 else 0.0
    is_friday = 1.0 if day_of_week == 4 else 0.0

    # 祝日
    is_holiday = 1.0 if (dt.month, dt.day) in HOLIDAYS_2026 else 0.0

    # TODO: イベントフラグ（イベントAPI or 手動登録）
    is_event = 0.0
    event_distance_km = 0.0

    return [
        float(hour),
        float(day_of_week),
        is_lunch,
        is_dinner,
        is_late_night,
        is_weekend,
        is_friday,
        is_holiday,
        is_event,
        event_distance_km,
    ]
