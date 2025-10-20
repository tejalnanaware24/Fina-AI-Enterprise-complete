from fastapi import APIRouter
from pydantic import BaseModel
from services.openai_service import summarize_financials

router = APIRouter()

class AnalyzeRequest(BaseModel):
    metrics: dict

@router.post("/analyze")
async def analyze_financials(req: AnalyzeRequest):
    # Minimal mock analysis for MVP
    metrics = req.metrics
    revenue = metrics.get('revenue', 0)
    expenses = metrics.get('expenses', 0)
    profit = revenue - expenses
    insight = "profit positive" if profit >= 0 else "profit negative"

    # Call OpenAI summarization (may return mock if not configured)
    text_blob = f"Revenue: {revenue}\nExpenses: {expenses}\nProfit: {profit}"
    ai_summary = summarize_financials(text_blob)

    return {
        "revenue": revenue,
        "expenses": expenses,
        "profit": profit,
        "insight": insight,
        "ai_summary": ai_summary,
        "note": "AI summary provided by services.openai_service.summarize_financials"
    }
