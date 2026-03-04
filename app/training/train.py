"""
LightGBM モデルの学習。

1. データセット生成（or 読み込み）
2. 特徴量と目的変数を分離
3. train / val / test 分割
4. LightGBM で学習
5. models/model.pkl に保存
"""

import pickle
from pathlib import Path

import lightgbm as lgb
from sklearn.model_selection import train_test_split

from app.config import settings
from app.training.dataset import generate_synthetic_dataset
from app.training.evaluate import evaluate_model


# モデルに入力する特徴量カラム（この順序が推論時と一致する必要がある）
FEATURE_COLUMNS = [
    # 静的特徴量
    "store_density",
    "population_density",
    "office_density",
    "station_passengers",
    # 動的特徴量（天気）
    "temp",
    "rain_mm",
    "precip_prob",
    "is_rainy",
    # 時間系特徴量
    "hour",
    "day_of_week",
    "is_lunch",
    "is_dinner",
    "is_late_night",
    "is_weekend",
    "is_friday",
    "is_holiday",
    "is_event",
    "event_distance_km",
]

TARGET_COLUMN = "hourly_wage"


def train(n_samples: int = 5000) -> lgb.LGBMRegressor:
    """
    学習パイプラインを実行し、モデルを保存して返す。
    """
    # 1. データ準備
    df = generate_synthetic_dataset(n=n_samples)

    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]

    # 2. 分割: train 70% / val 15% / test 15%
    X_train, X_temp, y_train, y_temp = train_test_split(
        X, y, test_size=0.3, random_state=42
    )
    X_val, X_test, y_val, y_test = train_test_split(
        X_temp, y_temp, test_size=0.5, random_state=42
    )

    # 3. LightGBM 学習
    model = lgb.LGBMRegressor(
        n_estimators=300,
        learning_rate=0.05,
        max_depth=6,
        num_leaves=31,
        random_state=42,
        verbose=-1,
    )

    model.fit(
        X_train,
        y_train,
        eval_set=[(X_val, y_val)],
        eval_metric="rmse",
    )

    # 4. 評価
    metrics = evaluate_model(model, X_train, y_train, X_val, y_val, X_test, y_test)
    print(f"Train RMSE: {metrics['train_rmse']:.1f}")
    print(f"Val   RMSE: {metrics['val_rmse']:.1f}")
    print(f"Test  RMSE: {metrics['test_rmse']:.1f}")

    # 5. 保存
    model_path = Path(settings.model_path)
    model_path.parent.mkdir(parents=True, exist_ok=True)
    with open(model_path, "wb") as f:
        pickle.dump(model, f)
    print(f"Model saved to {model_path}")

    return model
