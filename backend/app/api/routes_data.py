from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.data.repository import ingest_symbol, get_full_history

router = APIRouter(prefix="/api/data", tags=["data"])


@router.get("/ingest") 
def ingest(symbol: str, start: str, end: str, db: Session = Depends(get_db)):
    try:
        inserted = ingest_symbol(db, symbol.upper(), start, end)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    return {"symbol": symbol.upper(), "bars_inserted": inserted}


@router.get("/history/{symbol}")
def history(symbol: str, db: Session = Depends(get_db)):
    df = get_full_history(db, symbol.upper())
    if df.empty:
        raise HTTPException(status_code=404, detail=f"No stored data for {symbol.upper()}. POST /api/data/ingest first.")
    df = df.reset_index()
    df["timestamp"] = df["timestamp"].astype(str)
    return df.to_dict(orient="records")
