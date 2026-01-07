"""
Models Package
==============
Pydantic models for request/response validation.
"""

from .requests import (
    ChatRequest,
    RumorRequest,
    AnalysisRequest,
    ImpactRequest,
    InvestmentAdviceRequest,
    CompareRequest,
    ExplainRequest,
    ScreenerRequest,
    TimeFrame,
    RiskLevel,
    InvestmentStyle,
)

from .responses import (
    ChatResponse,
    TickerResolutionResponse,
    TickerMatch,
    StockAnalysisResponse,
    TechnicalIndicators,
    FundamentalData,
    RumorVerificationResponse,
    ImpactPredictionResponse,
    InvestmentAdviceResponse,
    PortfolioAllocation,
    Verdict,
    Recommendation,
    RiskCategory,
    WebSource,
    ImpactScenario,
)

__all__ = [
    # Requests
    "ChatRequest",
    "RumorRequest",
    "AnalysisRequest",
    "ImpactRequest",
    "InvestmentAdviceRequest",
    "CompareRequest",
    "ExplainRequest",
    "ScreenerRequest",
    "TimeFrame",
    "RiskLevel",
    "InvestmentStyle",
    # Responses
    "ChatResponse",
    "TickerResolutionResponse",
    "TickerMatch",
    "StockAnalysisResponse",
    "TechnicalIndicators",
    "FundamentalData",
    "RumorVerificationResponse",
    "ImpactPredictionResponse",
    "InvestmentAdviceResponse",
    "PortfolioAllocation",
    "Verdict",
    "Recommendation",
    "RiskCategory",
    "WebSource",
    "ImpactScenario",
]
