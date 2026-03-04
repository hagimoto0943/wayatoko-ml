"""
Redis接続の一元管理。

天気バッチ（書き込み）と推論サーバー（読み取り）の両方がこれを使う。
接続インスタンスを使い回すことで、コネクション数を節約する。
"""

import redis

from app.config import settings

_client: redis.Redis | None = None


def get_redis() -> redis.Redis:
    """Redis接続を取得。初回呼び出し時に接続を作成し、以降は使い回す。"""
    global _client
    if _client is None:
        _client = redis.from_url(settings.redis_url, decode_responses=True)
    return _client
