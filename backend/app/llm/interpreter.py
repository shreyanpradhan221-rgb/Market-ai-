"""
Claude integration: interprets STRUCTURED market data (indicator values,
model probability estimates, backtest stats) into a plain-language,
appropriately hedged summary. Claude is never the source of the numbers -
it only explains numbers that were already computed deterministically
elsewhere in this app.

API key is read from the environment (ANTHROPIC_API_KEY via app.config) -
never hardcoded.
"""
from __future__ import annotations

from anthropic import Anthropic

from app.config import settings

_SYSTEM_PROMPT = """You are a market-data interpreter for an educational \
paper-trading app. You will be given structured technical indicator \
values, a model-estimated probability, and/or backtest statistics as JSON.

Rules you must always follow:
- Never state or imply that a future price movement is certain.
- Always describe model probabilities as estimates based on historical \
patterns, not predictions of fact.
- Clearly distinguish historical/backtested results from live/paper results.
- Keep the summary concise (3-5 sentences), plain-language, and neutral \
in tone - do not give investment advice or tell the user to buy/sell.
"""


def interpret_market_data(structured_data: dict) -> str:
    """
    structured_data: a JSON-serializable dict of indicators/probabilities/
    backtest stats to summarize in plain language.
    """
    if not settings.anthropic_api_key:
        raise RuntimeError(
            "ANTHROPIC_API_KEY is not set. Add it to your .env file (see .env.example)."
        )

    client = Anthropic(api_key=settings.anthropic_api_key)
    response = client.messages.create(
        model=settings.anthropic_model,
        max_tokens=400,
        system=_SYSTEM_PROMPT,
        messages=[{
            "role": "user",
            "content": f"Summarize this market data for a user:\n\n{structured_data}",
        }],
    )
    return "".join(block.text for block in response.content if block.type == "text")
