"""
特徴量ベクトル構築（全特徴量を結合）。

**最重要ファイル**: 学習時と推論時の両方がこの関数を通る。
これにより Training-Serving Skew（学習時と推論時で特徴量の作り方が違うバグ）を防ぐ。
"""

from datetime import datetime

from app.features.static import get_static_features
from app.features.dynamic import get_dynamic_features
from app.features.temporal import get_temporal_features


def build_features(area_id: str, dt: datetime) -> list[float]:
    """
    area_id と datetime から、モデルが期待する特徴量ベクトルを構築する。

    Returns:
        モデルの入力特徴量（順序固定のリスト）
    """
    static = get_static_features(area_id)
    dynamic = get_dynamic_features(area_id, dt)
    temporal = get_temporal_features(dt)

    # 順序を固定して結合（モデルの学習時と同じ順序であること）
    features = [
        *static,
        *dynamic,
        *temporal,
    ]

    return features
