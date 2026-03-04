"""
学習実行エントリポイント。

使い方:
  python scripts/train.py

ロジックは app/training/ にあり、ここは呼び出すだけ。
"""

from app.training.train import train
from app.training.visualize import plot_feature_importance


if __name__ == "__main__":
    model = train()
    plot_feature_importance(model)
