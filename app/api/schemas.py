"""
Pydantic 型定義。

watatoko-api との契約: リクエスト/レスポンスの形を明示的に定義する。
ここを変えたら watatoko-api 側も合わせて更新が必要。
"""

from datetime import datetime

from pydantic import BaseModel, Field


class PredictRequest(BaseModel):
    area_id: str = Field(..., description="エリアID（例: shibuya_ku）")
    datetime: datetime = Field(
        ..., description="予測対象の日時（ISO 8601）"
    )
    # weather は area_id + datetime から Redis 経由で自動取得するので不要


class PredictResponse(BaseModel):
    predicted_hourly_wage: float = Field(
        ..., description="予測時給（円）"
    )
    confidence: float = Field(
        ..., ge=0.0, le=1.0, description="予測の信頼度（0〜1）"
    )
