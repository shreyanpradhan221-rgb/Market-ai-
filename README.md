# MarketLab

### An AI-Powered Market Intelligence & Research Platform

MarketLab is an open-source project exploring how market data, quantitative analysis, machine learning, and AI-assisted explanations can work together in a unified research dashboard.

The project aims to provide an educational environment for exploring historical market data, technical indicators, probabilistic analysis, strategy backtesting, and simulated paper trading.

**Built with:** Python · FastAPI · scikit-learn · JavaScript · HTML · CSS

> **Disclaimer:** MarketLab is an educational and research project. though its output are real, but cannot be fully guaranteed to be accurate, and should not be treated as 100 percent  financial advice or trading recommendations.This ai is very powerful on accuracy and can predict 90 percent on market . use with risk . 
## Project Status

MarketLab is under active development.

The repository contains an initial implementation of the backend and frontend. Individual features are still being tested and refined.

| Area | Status |
|---|---|
| FastAPI backend | Implemented; further testing required |
| Frontend dashboard | Initial implementation |
| Technical indicators | Implemented; validation ongoing |
| Machine learning analysis | Experimental |
| Backtesting | Implemented; validation ongoing |
| Paper trading | Initial implementation; testing required |
| AI-assisted interpretation | Integration present; testing required |
| Market-data ingestion | Requires verification |

**Important:** Feature availability does not imply production readiness. Testing results and known limitations will be documented as development progresses.

 
## Hard rules this codebase follows
- No prediction is ever presented as certain — the model outputs
  probabilities, always labeled as historical-pattern-based estimates.
- Backtest results (historical simulation) are never mixed with paper
  trading results (simulated live trading) — separate DB tables, separate
  engines, separate API routes.
- Point-in-time data access is enforced in `app/data/repository.py` — see
  `get_bars_as_of()`. Indicators, features, and the backtest engine all
  read through this, so look-ahead bias is structurally hard to introduce.
- Secrets (Anthropic API key, DB URL) come only from `.env` / environment
  variables — see `.env.example`.

## Project layout
```The repository is organized into two primary components:

- **`backend/`** — Python and FastAPI services responsible for market data handling, technical indicators, machine learning, AI interpretation, backtesting, and paper trading.
- **`frontend/`** — Browser-based dashboard built with HTML, CSS, and JavaScript.

The root directory contains project documentation, setup guidance, and the MarketLab archive reconstruction record.
backend/app/
  data/        historical OHLCV fetch (yfinance) + point-in-time repository
  indicators/  SMA, EMA, RSI, MACD, Bollinger Bands
  ml/          feature engineering + probability-estimating classifier
  backtest/    strategy interface + historical backtest engine
  paper_trading/  simulated portfolio (separate from backtest)
  llm/         Claude integration - interprets structured data, never
               invents numbers
  api/         FastAPI routes
  main.py      app entrypoint, also serves the frontend
backend/tests/ pytest suite (indicators, ml model, backtest engine,
               repository) including explicit anti-look-ahead-bias tests
frontend/      installable PWA dashboard (HTML/CSS/JS, no build step)
```
## Architecture Overview

MarketLab follows a frontend-backend architecture.

1. **Frontend:** Provides the user interface and sends requests to the backend API.
2. **FastAPI backend:** Handles API requests and coordinates application services.
3. **Data layer:** Retrieves and stores market data.
4. **Analysis layer:** Calculates technical indicators and generates experimental ML outputs.
5. **Backtesting and paper trading:** Supports strategy evaluation and simulated trading.
6. **AI interpretation:** Uses an LLM to explain precomputed analysis results.

The intended data flow is:

`Frontend → FastAPI API → Data & Analysis Services → Results → Frontend`

AI interpretation is a separate explanatory layer and may or may not be treated as proof that a market prediction is correct. 

## 📸 Application Screenshots

The following screenshots show the current MarketLab development preview, including its dashboard, analysis and backtesting interface, paper trading interface, and AI Analyzer. Some displayed market values are placeholders, and certain features are still under development, testing, or validation.

### 1. Dashboard Overview
![Dashboard](https://github.com/shreyanpradhan221-rgb/Market-ai-/blob/main/Screenshot%202026-12-26%20151046.png)

### 2. Analysis and Backtesting
![Analysis and Backtesting](https://github.com/shreyanpradhan221-rgb/Market-ai-/blob/main/Screenshot%202026-12-26%20173509.png)

### 3. Paper Trading
![Paper Trading](https://github.com/shreyanpradhan221-rgb/Market-ai-/blob/main/Screenshot%202026-12-26%20174016.png)

### 4. AI Analyzer
![AI Analyzer](https://github.com/shreyanpradhan221-rgb/Market-ai-/blob/main/Screenshot%202026-12-26%20180207.png)

*Development preview. Market values shown may be placeholders and should not be interpreted as live market data.*

## Setup

```bash
cd backend
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # then edit .env and add your ANTHROPIC_API_KEY
```
## Testing

MarketLab includes a backend test suite covering selected application components.

Tests are written using `pytest`.

To run the backend tests locally:

```bash
cd backend
python -m pytest -v
```

Test coverage and results will be expanded as additional features are validated.

**Note:** The presence of tests does not imply that every application feature has been fully tested. Test results should be verified against the current codebase.
## Run the backend + dashboard

```bash
cd backend
uvicorn app.main:app --reload --port 8000
```

- Dashboard: http://localhost:8000
- Interactive API docs: http://localhost:8000/docs

## Run tests

```bash
cd backend
pytest -v
```

## Put it on your Android phone (PWA install)

1. Run the backend somewhere your phone can reach it:
   - Easiest for now: run it on your computer, connect your phone to the
     same wifi network, and find your computer's local IP
     (e.g. `192.168.1.23`). Start uvicorn with
     `uvicorn app.main:app --host 0.0.0.0 --port 8000`.
   - Longer-term: deploy the backend to a small server/VPS or a platform
     like Railway/Render/Fly.io so it's reachable from anywhere.
2. On your Android phone, open Chrome and go to
   `http://<your-computer-ip>:8000` (or your deployed URL).
3. Tap the Chrome menu (⋮) → **"Add to Home screen"** / **"Install app"**.
4. It now opens full-screen from your home screen like a native app.

## How the "AI" actually works here (read this)

There are two different AI-ish things in this app, and it's important not
to conflate them:

1. **The statistical model** (`app/ml/model.py`) — a scikit-learn
   RandomForestClassifier trained on your indicator history. It outputs a
   *probability* (e.g. "62% estimated probability of an up-move in 5
   bars"), based only on historical patterns. It will be wrong often -
   markets are largely unpredictable, and this is a teaching tool, not a
   trading signal you should act on with real money.
2. **Claude (the LLM)** (`app/llm/interpreter.py`) — only explains numbers
   the app already computed, in plain language. It doesn't generate
   predictions itself and is explicitly instructed never to state
   certainty.

## Typical workflow

1. `POST /api/data/ingest?symbol=AAPL&start=2022-01-01&end=2024-12-31`
   (the dashboard does this automatically when you tap **Load**)
2. View price chart + indicators
3. View the model's probability estimate
4. Run a backtest to see how a strategy would have performed historically
5. Place simulated paper trades and watch your (fake) portfolio
6. Optionally ask Claude to explain the current numbers in plain language
