# MarketLab — Educational Market Analysis & Paper Trading

An educational app for analyzing historical market data, computing technical
indicators, estimating (probabilistic, non-guaranteed) future price
movement with a scikit-learn model, backtesting strategies, running a
simulated paper-trading account, and viewing it all in a mobile-installable
web dashboard (works as an Android "app" via PWA install).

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
```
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

## Setup

```bash
cd backend
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env            # then edit .env and add your ANTHROPIC_API_KEY
```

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
