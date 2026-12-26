"""
Paper trading engine - SIMULATED trading against the latest available
price data. This is intentionally a separate module/table from the
backtest engine (see models_db.py docstring): a paper account's state is
never derived from or mixed with backtest results.

No real money or real brokerage connection is involved. Every trade is
tagged with a note making that explicit.
"""
from __future__ import annotations

from dataclasses import dataclass

from sqlalchemy.orm import Session

from app.models_db import PaperAccount, PaperTrade


class InsufficientFundsError(Exception):
    pass


class InsufficientSharesError(Exception):
    pass


@dataclass
class PortfolioSnapshot:
    cash: float
    position_value: float
    total_equity: float
    positions: dict  # symbol -> quantity held


def get_or_create_account(db: Session, name: str, starting_cash: float = 10_000.0) -> PaperAccount:
    account = db.query(PaperAccount).filter_by(name=name).first()
    if account is None:
        account = PaperAccount(name=name, starting_cash=starting_cash, cash=starting_cash)
        db.add(account)
        db.commit()
        db.refresh(account)
    return account


def _current_position(db: Session, account_id: int, symbol: str) -> float:
    buys = db.query(PaperTrade).filter_by(account_id=account_id, symbol=symbol, side="buy").all()
    sells = db.query(PaperTrade).filter_by(account_id=account_id, symbol=symbol, side="sell").all()
    return sum(t.quantity for t in buys) - sum(t.quantity for t in sells)


def place_order(db: Session, account: PaperAccount, symbol: str, side: str,
                 quantity: float, current_price: float) -> PaperTrade:
    """
    Executes a simulated market order at `current_price` (caller supplies
    the latest known price - this module has no data access of its own,
    keeping it decoupled from the historical data layer used in backtests).
    """
    if side not in ("buy", "sell"):
        raise ValueError("side must be 'buy' or 'sell'")

    cost = quantity * current_price
    if side == "buy":
        if cost > account.cash:
            raise InsufficientFundsError(
                f"Order costs {cost:.2f} but account only has {account.cash:.2f} cash."
            )
        account.cash -= cost
    else:
        held = _current_position(db, account.id, symbol)
        if quantity > held:
            raise InsufficientSharesError(
                f"Trying to sell {quantity} shares of {symbol} but only {held} held."
            )
        account.cash += cost

    trade = PaperTrade(
        account_id=account.id, symbol=symbol, side=side,
        quantity=quantity, price=current_price,
        note="SIMULATED - paper trade only, no real money involved",
    )
    db.add(trade)
    db.commit()
    db.refresh(trade)
    return trade


def get_portfolio_snapshot(db: Session, account: PaperAccount,
                            current_prices: dict[str, float]) -> PortfolioSnapshot:
    """current_prices: {symbol: latest_price} for every symbol held."""
    trades = db.query(PaperTrade).filter_by(account_id=account.id).all()
    positions: dict[str, float] = {}
    for t in trades:
        sign = 1 if t.side == "buy" else -1
        positions[t.symbol] = positions.get(t.symbol, 0.0) + sign * t.quantity
    positions = {s: q for s, q in positions.items() if abs(q) > 1e-9}

    position_value = sum(q * current_prices.get(s, 0.0) for s, q in positions.items())
    return PortfolioSnapshot(
        cash=account.cash, position_value=position_value,
        total_equity=account.cash + position_value, positions=positions,
    )
