
import numpy as np
import pandas as pd

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.data.repository import get_full_history
from app.indicators.technical import add_all_indicators

router = APIRouter(prefix="/api/indicators", tags=["indicators"])


@router.get("/{symbol}")
def indicators(symbol: str, db: Session = Depends(get_db)):
    df = get_full_history(db, symbol.upper())

    if df.empty:
        raise HTTPException(
            status_code=404,
            detail=f"No stored data for {symbol.upper()}."
        )

    out = add_all_indicators(df).reset_index()

    if "timestamp" in out.columns:
        out["timestamp"] = out["timestamp"].astype(str)

    # Replace infinite values and NaN values with JSON-compatible nulls.
    out = out.replace([np.inf, -np.inf], np.nan)
    out = out.astype(object).where(pd.notna(out), None)

    return out.to_dict(orient="records")
