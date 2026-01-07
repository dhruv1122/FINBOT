"""
Financial Intelligence Platform - Main Application
===================================================
FastAPI application for Indian stock market analysis.

Run with: uvicorn main:app --reload
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import logging
from typing import Optional
import json

# Models
from models import (
    ChatRequest,
    RumorRequest,
    AnalysisRequest,
    ImpactRequest,
    InvestmentAdviceRequest,
    ExplainRequest,
)

# Services
from services.data_fetcher import DataFetcher, format_market_cap
from services.technical_analysis import TechnicalAnalyzer
from services.ticker_resolver import TickerResolver
from services.claude_ai import ClaudeAI

# Config
from config import INDICES

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# =============================================================================
# APP SETUP
# =============================================================================

app = FastAPI(
    title="🇮🇳 Indian Financial Intelligence Platform",
    description="""
    AI-powered stock analysis for Indian markets (NSE/BSE).
    
    Features:
    - Natural language queries in Hindi/English
    - Rumor/tip verification with web search
    - Technical & fundamental analysis
    - Impact prediction
    - Personalized investment advice
    - Financial education
    """,
    version="1.0.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services (lazy initialization for Claude)
data_fetcher = DataFetcher()
technical_analyzer = TechnicalAnalyzer()
ticker_resolver = TickerResolver()

# Claude AI - initialized lazily to avoid startup errors
_claude_ai = None

def get_claude_ai():
    """Get Claude AI instance (lazy initialization)."""
    global _claude_ai
    if _claude_ai is None:
        _claude_ai = ClaudeAI()
    return _claude_ai


# =============================================================================
# HEALTH CHECK
# =============================================================================

@app.get("/")
async def root():
    return {"status": "running", "app": "Indian Financial Intelligence Platform"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


# =============================================================================
# MAIN CHAT ENDPOINT
# =============================================================================

@app.post("/api/chat")
async def chat(request: ChatRequest):
    """Main chat endpoint - handles all types of queries."""
    try:
        message = request.message
        
        # Understand intent
        intent_response = get_claude_ai().understand_intent(message)
        
        try:
            intent_data = json.loads(intent_response.message)
        except:
            intent_data = {"intent": "general_question"}
        
        intent = intent_data.get("intent", "general_question")
        companies = intent_data.get("companies", [])
        
        # Resolve tickers
        resolved_tickers = []
        for company in companies:
            resolution = ticker_resolver.resolve(company, fetch_prices=False)
            if resolution.success and resolution.single_match:
                resolved_tickers.append(resolution.selected_ticker)
            elif resolution.needs_clarification:
                return {
                    "response_type": "clarification",
                    "message": resolution.clarification_message,
                    "needs_clarification": True
                }
        
        # Handle based on intent
        if intent == "verify_rumor" and resolved_tickers:
            return await _handle_rumor_verification(
                message, resolved_tickers[0], intent_data.get("claim", message)
            )
        
        elif intent == "analyze_stock" and resolved_tickers:
            return await _handle_stock_analysis(resolved_tickers[0], message)
        
        elif intent == "explain_term":
            response = get_claude_ai().explain_term(intent_data.get("term", message))
            return {"response_type": "education", "message": response.message}
        
        else:
            response = get_claude_ai().chat(message, enable_web_search=True)
            return {
                "response_type": "general",
                "message": response.message,
                "sources": response.sources
            }
    
    except Exception as e:
        logger.error(f"Error in chat: {e}")
        return JSONResponse(status_code=500, content={"error": str(e)})


# =============================================================================
# RUMOR VERIFICATION
# =============================================================================

@app.post("/api/verify")
async def verify_rumor(request: RumorRequest):
    """Verify a rumor or tip."""
    try:
        rumor = request.rumor
        ticker = request.ticker
        
        if not ticker:
            resolution = ticker_resolver.resolve(rumor, fetch_prices=False)
            if resolution.success and resolution.single_match:
                ticker = resolution.selected_ticker
            else:
                return {
                    "success": False,
                    "needs_clarification": True,
                    "message": resolution.clarification_message
                }
        
        return await _handle_rumor_verification(rumor, ticker, rumor)
    
    except Exception as e:
        logger.error(f"Error: {e}")
        return JSONResponse(status_code=500, content={"error": str(e)})


async def _handle_rumor_verification(original_message: str, ticker: str, claim: str):
    stock_data = data_fetcher.get_stock_data(ticker)
    if not stock_data:
        return {"success": False, "message": f"Could not fetch data for {ticker}"}
    
    tech_analysis = technical_analyzer.analyze(stock_data.history, stock_data.current_price)
    tech_dict = tech_analysis.__dict__ if tech_analysis else {}
    fundamentals = data_fetcher.get_fundamentals(ticker) or {}
    
    response = get_claude_ai().verify_rumor(
        rumor=claim,
        ticker=ticker,
        company_name=stock_data.name,
        stock_data={
            "current_price": stock_data.current_price,
            "week_52_high": stock_data.week_52_high,
            "week_52_low": stock_data.week_52_low,
            "market_cap": format_market_cap(stock_data.market_cap),
        },
        technical_analysis=tech_dict,
        fundamental_data=fundamentals
    )
    
    return {
        "success": response.success,
        "ticker": ticker,
        "company_name": stock_data.name,
        "message": response.message,
        "sources": response.sources
    }


# =============================================================================
# STOCK ANALYSIS
# =============================================================================

@app.post("/api/analyze")
async def analyze_stock(request: AnalysisRequest):
    """Get comprehensive stock analysis."""
    try:
        return await _handle_stock_analysis(request.ticker)
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})


async def _handle_stock_analysis(ticker: str, user_question: str = None):
    stock_data = data_fetcher.get_stock_data(ticker)
    if not stock_data:
        return {"success": False, "message": f"Could not fetch data for {ticker}"}
    
    tech_analysis = technical_analyzer.analyze(stock_data.history, stock_data.current_price)
    tech_dict = tech_analysis.__dict__ if tech_analysis else {}
    fundamentals = data_fetcher.get_fundamentals(ticker) or {}
    
    response = get_claude_ai().analyze_stock(
        ticker=ticker,
        company_name=stock_data.name,
        stock_data={
            "current_price": stock_data.current_price,
            "day_change_percent": ((stock_data.current_price - stock_data.previous_close) / stock_data.previous_close * 100) if stock_data.previous_close else 0,
            "week_52_high": stock_data.week_52_high,
            "week_52_low": stock_data.week_52_low,
            "market_cap": format_market_cap(stock_data.market_cap),
            "pe_ratio": stock_data.pe_ratio,
            "sector": stock_data.sector,
        },
        technical_analysis=tech_dict,
        fundamental_data=fundamentals,
        user_question=user_question
    )
    
    return {
        "success": response.success,
        "ticker": ticker,
        "company_name": stock_data.name,
        "current_price": stock_data.current_price,
        "technicals": tech_dict,
        "message": response.message,
        "sources": response.sources
    }


# =============================================================================
# OTHER ENDPOINTS
# =============================================================================

@app.post("/api/predict-impact")
async def predict_impact(request: ImpactRequest):
    """Predict impact of an event."""
    try:
        stock_data = data_fetcher.get_stock_data(request.ticker)
        if not stock_data:
            return {"success": False, "message": f"Could not fetch data"}
        
        response = get_claude_ai().predict_impact(
            ticker=request.ticker,
            company_name=stock_data.name,
            event=request.event,
            current_price=stock_data.current_price,
            stock_data={"market_cap": format_market_cap(stock_data.market_cap)}
        )
        
        return {"success": response.success, "message": response.message}
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})


@app.post("/api/advice")
async def get_advice(request: InvestmentAdviceRequest):
    """Get personalized investment advice."""
    try:
        response = get_claude_ai().give_investment_advice(
            capital=request.capital,
            risk_level=request.risk_level.value,
            experience_years=request.experience_years,
            investment_horizon=request.investment_horizon_years,
            interested_in_fno=request.interested_in_fno
        )
        return {"success": response.success, "message": response.message}
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})


@app.post("/api/explain")
async def explain_term(request: ExplainRequest):
    """Explain a financial term."""
    try:
        response = get_claude_ai().explain_term(request.term, request.language)
        return {"success": response.success, "message": response.message}
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})


@app.get("/api/stock/{ticker}")
async def get_stock(ticker: str):
    """Get quick stock data."""
    stock_data = data_fetcher.get_stock_data(ticker)
    if not stock_data:
        raise HTTPException(status_code=404, detail="Stock not found")
    
    return {
        "ticker": stock_data.ticker,
        "name": stock_data.name,
        "price": stock_data.current_price,
        "change_percent": ((stock_data.current_price - stock_data.previous_close) / stock_data.previous_close * 100) if stock_data.previous_close else 0,
        "market_cap": format_market_cap(stock_data.market_cap),
    }


@app.get("/api/resolve/{query}")
async def resolve_ticker_endpoint(query: str):
    """Resolve company name to ticker."""
    resolution = ticker_resolver.resolve(query, fetch_prices=True)
    return {
        "success": resolution.success,
        "selected_ticker": resolution.selected_ticker,
        "matches": [m.__dict__ for m in resolution.matches],
        "needs_clarification": resolution.needs_clarification
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
