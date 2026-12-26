from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.data.repository import get_full_history
from app.paper_trading.engine import (get_or_create_account, place_order,
                                       get_portfolio_snapshot,
                                       InsufficientFundsError, InsufficientSharesError)

router = APIRouter(prefix="/api/paper", tags=["paper-trading"])


@router.post("/account/{name}")
def create_account(name: str, starting_cash: float = 10_000.0, db: Session = Depends(get_db)):
    account = get_or_create_account(db, name, starting_cash)
    return {"account": account.name, "cash": account.cash}


@router.post("/account/{name}/order")
def order(name: str, symbol: str, side: str, quantity: float, db: Session = Depends(get_db)):
    account = get_or_create_account(db, name)
    history = get_full_history(db, symbol.upper())
    if history.empty:
        raise HTTPException(status_code=404, detail=f"No stored data for {symbol.upper()}. Ingest it first.")
    latest_price = float(history["close"].iloc[-1])

    try:
        trade = place_order(db, account, symbol.upper(), side, quantity, latest_price)
    except (InsufficientFundsError, InsufficientSharesError) as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    return {
        "trade_id": trade.id, "symbol": trade.symbol, "side": trade.side,
        "quantity": trade.quantity, "price": trade.price,
        "note": trade.note,
    }


@router.get("/account/{name}/portfolio")
def portfolio(name: str, db: Session = Depends(get_db)):
    account = get_or_create_account(db, name)
    positions = get_portfolio_snapshot(db, account, current_prices={}).positions
    current_prices = {}
    for symbol in positions:
        hist = get_full_history(db, symbol)
        if not hist.empty:
            current_prices[symbol] = float(hist["close"].iloc[-1])
    snapshot = get_portfolio_snapshot(db, account, current_prices)
    return {
        "account": name,
        "cash": snapshot.cash,
        "position_value": snapshot.position_value,
        "total_equity": snapshot.total_equity,
        "positions": snapshot.positions,
        "note": "SIMULATED paper-trading portfolio - not real money.",
    }
