"""
Feature importance の可視化。

学習後にどの特徴量がモデルの予測に寄与しているかを可視化する。
- LightGBM built-in importance（高速）
- SHAP（将来：より詳細な寄与分析）
"""

import lightgbm as lgb
import matplotlib
import matplotlib.pyplot as plt

matplotlib.use("Agg")  # サーバー環境でも動くように


def plot_feature_importance(
    model: lgb.LGBMRegressor,
    output_path: str = "models/feature_importance.png",
    top_n: int = 15,
) -> None:
    """
    Feature importance をバーチャートで保存する。

    Args:
        model: 学習済み LightGBM モデル
        output_path: 画像の保存先
        top_n: 上位何個の特徴量を表示するか
    """
    importance = model.feature_importances_
    feature_names = model.feature_name_

    sorted_idx = importance.argsort()[::-1][:top_n]

    plt.figure(figsize=(10, 6))
    plt.barh(
        [feature_names[i] for i in reversed(sorted_idx)],
        [importance[i] for i in reversed(sorted_idx)],
    )
    plt.xlabel("Importance")
    plt.title("Feature Importance (Top {})".format(top_n))
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()
    print(f"Feature importance saved to {output_path}")
