"""
全モジュール共通の設定管理。

Pydantic BaseSettings を使い、.env ファイルと環境変数の両方から読み込む。
Railway上では環境変数で上書きされ、ローカルでは .env が使われる。
"""

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # Redis
    redis_url: str = "redis://localhost:6379"

    # モデル
    model_path: str = "models/model.pkl"

    # 天気バッチ
    weather_update_interval_min: int = 10

    model_config = {"env_file": ".env"}


settings = Settings()
