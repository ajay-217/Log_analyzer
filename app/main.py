from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from app.routes import pages, analyzer_routes

app = FastAPI(
    title="HCL Log Intelligence Portal",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent.parent

(BASE_DIR / "logs").mkdir(exist_ok=True)
(BASE_DIR / "static" / "images").mkdir(parents=True, exist_ok=True)
(BASE_DIR / "static" / "data").mkdir(parents=True, exist_ok=True)

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

app.include_router(pages.router)
app.include_router(analyzer_routes.router)

@app.get("/api/health")
def health():
    return {"status": "OK"}
from app.utils.logger import logger

@app.on_event("startup")
def startup_event():
    logger.info("HCL Log Intelligence Portal started successfully")

@app.on_event("shutdown")
def shutdown_event():
    logger.info("HCL Log Intelligence Portal stopped")
