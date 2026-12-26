from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.data.repository import get_full_history
from app.backtest.engine import run_backtest
from app.backtest.strategy import ModelThresholdStrategy, SmaCrossoverStrategy
from app.ml.model import PriceMovementEstimator
from app.models_db import BacktestRun

router = APIRouter(prefix="/api/backtest", tags=["backtest"])

STRATEGIES = {"sma_crossover": SmaCrossoverStrategy, "model_threshold": ModelThresholdStrategy}


@router.post("/run/{symbol}")
def run(symbol: str, strategy_name: str = "sma_crossover",
        starting_cash: float = 10_000.0, db: Session = Depends(get_db)):
    """
    Runs a HISTORICAL backtest only. Results describe what would have
    happened in the past under this strategy - they are not a forecast
    and are stored separately from any paper-trading account.
    """
    if strategy_name not in STRATEGIES:
        raise HTTPException(status_code=400, detail=f"Unknown strategy. Choose from {list(STRATEGIES)}")

    df = get_full_history(db, symbol.upper())
    if df.empty:
        raise HTTPException(status_code=404, detail=f"No stored data for {symbol.upper()}.")

    strategy = STRATEGIES[strategy_name]()
    model = None
    if strategy_name == "model_threshold":
        model = PriceMovementEstimator()
        try:
            model.train(df)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc))

    try:
        result = run_backtest(df, strategy, model=model, starting_cash=starting_cash)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    run_record = BacktestRun(
        symbol=symbol.upper(), strategy_name=strategy_name,
        start_date=df.index[0].to_pydatetime(), end_date=df.index[-1].to_pydatetime(),
        final_equity=result.final_equity, total_return_pct=result.total_return_pct,
        max_drawdown_pct=result.max_drawdown_pct, num_trades=result.num_trades,
        win_rate_pct=result.win_rate_pct,
    )
    db.add(run_record)
    db.commit()

    return {
        "symbol": symbol.upper(),
        "strategy": strategy_name,
        "final_equity": result.final_equity,
        "total_return_pct": result.total_return_pct,
        "max_drawdown_pct": result.max_drawdown_pct,
        "num_trades": result.num_trades,
        "win_rate_pct": result.win_rate_pct,
        "note": "HISTORICAL BACKTEST RESULT - not a live/paper trading result, not a forecast.",
    }
