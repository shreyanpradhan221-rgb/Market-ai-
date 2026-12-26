"""
SQLAlchemy ORM models.

PriceBar        - raw historical OHLCV data (the immutable ground truth)
BacktestRun     - metadata + results for one backtest execution
PaperAccount    - a single paper-trading portfolio
PaperTrade      - one simulated order/fill within a PaperAccount

BacktestRun and PaperTrade are intentionally separate tables with no shared
mutable state, so a backtest result can never be confused with, or leak
into, live/paper trading results (see project rule: separate historical
backtesting from live/paper results).
"""
from datetime import datetime

from sqlalchemy import (Column, Integer, String, Float, DateTime, ForeignKey,
                         UniqueConstraint)
from sqlalchemy.orm import relationship

from app.database import Base


class PriceBar(Base):
    __tablename__ = "price_bars"
    __table_args__ = (UniqueConstraint("symbol", "timestamp", name="uix_symbol_ts"),)

    id = Column(Integer, primary_key=True)
    symbol = Column(String, index=True, nullable=False)
    timestamp = Column(DateTime, index=True, nullable=False)  # bar close time (UTC)
    open = Column(Float, nullable=False)
    high = Column(Float, nullable=False)
    low = Column(Float, nullable=False)
    close = Column(Float, nullable=False)
    volume = Column(Float, nullable=False)


class BacktestRun(Base):
    __tablename__ = "backtest_runs"

    id = Column(Integer, primary_key=True)
    symbol = Column(String, index=True, nullable=False)
    strategy_name = Column(String, nullable=False)
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    final_equity = Column(Float, nullable=False)
    total_return_pct = Column(Float, nullable=False)
    max_drawdown_pct = Column(Float, nullable=False)
    num_trades = Column(Integer, nullable=False)
    win_rate_pct = Column(Float, nullable=False)


class PaperAccount(Base):
    __tablename__ = "paper_accounts"

    id = Column(Integer, primary_key=True)
    name = Column(String, unique=True, nullable=False)
    starting_cash = Column(Float, nullable=False, default=10000.0)
    cash = Column(Float, nullable=False, default=10000.0)
    created_at = Column(DateTime, default=datetime.utcnow)

    trades = relationship("PaperTrade", back_populates="account")


class PaperTrade(Base):
    __tablename__ = "paper_trades"

    id = Column(Integer, primary_key=True)
    account_id = Column(Integer, ForeignKey("paper_accounts.id"), nullable=False)
    symbol = Column(String, index=True, nullable=False)
    side = Column(String, nullable=False)  # "buy" or "sell"
    quantity = Column(Float, nullable=False)
    price = Column(Float, nullable=False)
    executed_at = Column(DateTime, default=datetime.utcnow)
    note = Column(String, nullable=True)  # e.g. "simulated - not a real trade"

    account = relationship("PaperAccount", back_populates="trades")
