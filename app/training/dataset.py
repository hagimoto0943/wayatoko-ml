"""
訓練データの生成・読み込み。

MVPフェーズ:
  合成データを生成（エリアスコアベース）。
  既存の main.py のデータ生成ロジックを整理して移植。

ユーザーデータ蓄積後:
  DB から実際の配達実績データを取得する関数に置き換え。
"""

import random

import numpy as np
import pandas as pd

from app.features.temporal import HOLIDAYS_2026


# 東京23区のエリア定義（base_score はエリアの基本スコア）
AREA_CONFIG = {
    "shibuya_ku": {"base_score": 1800, "store_density": 0.9},
    "shinjuku_ku": {"base_score": 1750, "store_density": 0.95},
    "minato_ku": {"base_score": 1700, "store_density": 0.85},
    "chiyoda_ku": {"base_score": 1650, "store_density": 0.7},
    "toshima_ku": {"base_score": 1600, "store_density": 0.8},
    "meguro_ku": {"base_score": 1550, "store_density": 0.75},
    "setagaya_ku": {"base_score": 1500, "store_density": 0.7},
    "nakano_ku": {"base_score": 1450, "store_density": 0.65},
}


def generate_synthetic_dataset(n: int = 5000, seed: int = 42) -> pd.DataFrame:
    """
    合成データを生成する。

    既存 main.py のロジックを踏襲しつつ、
    特徴量設計に合わせて拡張している。

    Args:
        n: 生成するレコード数
        seed: 乱数シード（再現性のため）

    Returns:
        特徴量 + 目的変数を含む DataFrame
    """
    random.seed(seed)
    np.random.seed(seed)

    records = []
    area_ids = list(AREA_CONFIG.keys())

    for _ in range(n):
        area_id = random.choice(area_ids)
        config = AREA_CONFIG[area_id]

        hour = random.randint(10, 23)
        day_of_week = random.randint(0, 6)
        month = random.randint(1, 12)
        day = random.randint(1, 28)

        temp = round(random.uniform(5, 35), 1)
        rain_mm = round(random.uniform(0, 20), 1) if random.random() < 0.3 else 0.0
        precip_prob = min(100, rain_mm * 5 + random.uniform(0, 20))
        is_rainy = 1 if rain_mm >= 1.0 else 0

        is_holiday = 1 if (month, day) in HOLIDAYS_2026 else 0
        is_weekend = 1 if day_of_week >= 5 else 0

        # --- 目的変数（時給）の計算 ---
        wage = config["base_score"]

        # 時間帯補正
        if 11 <= hour <= 14:
            wage += 200  # ランチ
        elif 17 <= hour <= 21:
            wage += 350  # ディナー
        else:
            wage -= 100  # オフピーク

        # 天気補正
        if is_rainy:
            wage *= 1.3

        # 曜日補正
        if day_of_week in (4, 5):  # 金・土
            wage += 250
        elif day_of_week == 6:  # 日
            wage -= 100

        # ノイズ
        wage += np.random.normal(0, 200)
        wage = max(800, wage)

        records.append({
            "area_id": area_id,
            "store_density": config["store_density"],
            "population_density": 0.0,  # TODO: 実データ
            "office_density": 0.0,      # TODO: 実データ
            "station_passengers": 0.0,  # TODO: 実データ
            "temp": temp,
            "rain_mm": rain_mm,
            "precip_prob": precip_prob,
            "is_rainy": is_rainy,
            "hour": hour,
            "day_of_week": day_of_week,
            "is_lunch": 1 if 11 <= hour <= 14 else 0,
            "is_dinner": 1 if 17 <= hour <= 21 else 0,
            "is_late_night": 1 if hour >= 22 or hour <= 2 else 0,
            "is_weekend": is_weekend,
            "is_friday": 1 if day_of_week == 4 else 0,
            "is_holiday": is_holiday,
            "is_event": 0,
            "event_distance_km": 0.0,
            "hourly_wage": round(wage),
        })

    return pd.DataFrame(records)
