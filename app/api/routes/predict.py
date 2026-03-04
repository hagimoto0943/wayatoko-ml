"""
POST /predict エンドポイント。

1. リクエストから area_id と datetime を受け取る
2. features/builder.py で特徴量ベクトルを構築
3. モデルで推論
4. レスポンスを返す
"""

from fastapi import APIRouter, HTTPException, Request

from app.api.schemas import PredictRequest, PredictResponse
from app.features.builder import build_features

router = APIRouter()


@router.post("/predict", response_model=PredictResponse)
async def predict(req: PredictRequest, request: Request):
    model = request.app.state.model
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")

    features = build_features(area_id=req.area_id, dt=req.datetime)

    prediction = model.predict([features])[0]

    # TODO: confidence の計算ロジックを実装
    confidence = 0.8

    return PredictResponse(
        predicted_hourly_wage=round(float(prediction), 0),
        confidence=confidence,
    )
