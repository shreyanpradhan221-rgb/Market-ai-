from fastapi import APIRouter, HTTPException

from app.llm.interpreter import interpret_market_data

router = APIRouter(prefix="/api/llm", tags=["llm"])


@router.post("/interpret")
def interpret(structured_data: dict):
    """
    Takes structured data you already computed (indicators, model
    probability, backtest stats) and returns a plain-language, hedged
    summary via Claude. Claude does not generate the numbers - only
    explains them.
    """
    try:
        summary = interpret_market_data(structured_data)
    except RuntimeError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    return {"summary": summary}
