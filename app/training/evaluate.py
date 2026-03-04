"""
モデル精度評価。

RMSE・MAE を計算し、基準を満たしているか判定する。
再学習バッチでは「前モデルより良ければ差し替え」の判断に使う。
"""

import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error


def evaluate_model(
    model,
    X_train, y_train,
    X_val, y_val,
    X_test, y_test,
) -> dict:
    """
    各データセットに対する評価指標を計算して返す。
    """
    pred_train = model.predict(X_train)
    pred_val = model.predict(X_val)
    pred_test = model.predict(X_test)

    return {
        "train_rmse": float(np.sqrt(mean_squared_error(y_train, pred_train))),
        "val_rmse": float(np.sqrt(mean_squared_error(y_val, pred_val))),
        "test_rmse": float(np.sqrt(mean_squared_error(y_test, pred_test))),
        "train_mae": float(mean_absolute_error(y_train, pred_train)),
        "val_mae": float(mean_absolute_error(y_val, pred_val)),
        "test_mae": float(mean_absolute_error(y_test, pred_test)),
    }
