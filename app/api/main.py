"""
FastAPI アプリケーション定義。

lifespan で起動時に model.pkl を RAM にロードし、
シャットダウン時にリソースを解放する。
"""

import pickle
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI

from app.config import settings
from app.api.routes.predict import router as predict_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """起動時: モデルをロード → app.state に格納。終了時: クリーンアップ。"""
    model_path = Path(settings.model_path)
    if model_path.exists():
        with open(model_path, "rb") as f:
            app.state.model = pickle.load(f)
    else:
        app.state.model = None

    yield

    app.state.model = None


app = FastAPI(title="watatoko ML API", lifespan=lifespan)
app.include_router(predict_router)


@app.get("/health")
async def health():
    return {
        "status": "ok",
        "model_loaded": app.state.model is not None,
    }
