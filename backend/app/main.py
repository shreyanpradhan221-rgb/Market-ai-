"""
FastAPI application entrypoint.

Run with:  uvicorn app.main:app --reload --port 8000
Then open: http://localhost:8000  (serves the PWA dashboard)
           http://localhost:8000/docs  (interactive API docs)
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.database import init_db
from app.api import (routes_data, routes_indicators, routes_model,
                      routes_backtest, routes_paper, routes_llm)

app = FastAPI(
    title="Market Analysis & Paper Trading (Educational)", 
    description=(
        "market-analysis and broker-trading app. "
        "All predictions are probabilistic estimates, not guarantees. "
        "Backtest results are historical simulations, not forecasts. "
        "Paper trading  is available , uses simulated money only."
    ),
)

app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    init_db()


app.include_router(routes_data.router)
app.include_router(routes_indicators.router)
app.include_router(routes_model.router)
app.include_router(routes_backtest.router)
app.include_router(routes_paper.router)
app.include_router(routes_llm.router)

# Serve the PWA dashboard at "/"
app.mount("/", StaticFiles(directory="../frontend", html=True), name="frontend")
