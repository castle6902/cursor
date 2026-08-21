"""FastAPI application entry point.

Run locally with:

    uvicorn main:app --host 0.0.0.0 --port 8000 --reload

Interactive API docs are then available at http://localhost:8000/docs
"""

from fastapi import FastAPI

from bussiness.lap_file_parse.api import router as lap_router
from common.APIResponse import ApiResponse

app = FastAPI(
    title="LAP 自动化临检数据整理",
    description="解析实验室临检文件并回传到 DIPP 的服务",
    version="0.1.0",
)

app.include_router(lap_router)


@app.get("/health", tags=["system"])
def health():
    """Liveness probe used to verify the service is running."""
    return ApiResponse.success().with_message("服务运行正常").build()


@app.get("/", tags=["system"])
def root():
    return ApiResponse.success().with_data({"docs": "/docs", "health": "/health"}).build()
