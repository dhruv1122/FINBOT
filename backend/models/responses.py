"""
Response Models
===============
Pydantic models for API response structures.
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum


class Verdict(str, Enum):
    """Verdict for rumor verification."""
    TRUE = "TRUE"
    FALSE = "FALSE"
    PARTIALLY_TRUE = "PARTIALLY_TRUE"
    UNVERIFIED = "UNVERIFIED"
    SCAM = "SCAM"


class Recommendation(str, Enum):
    """Stock recommendation."""
    STRONG_BUY = "STRONG_BUY"
    BUY = "BUY"
    HOLD = "HOLD"
    SELL = "SELL"
    STRONG_SELL = "STRONG_SELL"


class RiskCategory(str, Enum):
    """Risk category."""
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    VERY_HIGH = "VERY_HIGH"


# =============================================================================
# TICKER RESOLUTION
# =============================================================================

class TickerMatch(BaseModel):
    """A single ticker match result."""
    ticker: str
    name: str
    exchange: str = "NSE"
    sector: Optional[str] = None
    market_cap: Optional[str] = None
    current_price: Optional[float] = None


class TickerResolutionResponse(BaseModel):
    """Response from ticker resolution."""
    success: bool
    single_match: bool = Field(
        description="True if only one match found (auto-selected)"
    )
    selected_ticker: Optional[str] = Field(
        default=None,
        description="Auto-selected ticker if single match"
    )
    matches: List[TickerMatch] = Field(
        default=[],
        description="List of matching tickers if multiple found"
    )
    needs_clarification: bool = Field(
        default=False,
        description="True if user needs to pick from multiple options"
    )
    clarification_message: Optional[str] = None


# =============================================================================
# TECHNICAL ANALYSIS
# =============================================================================

class TechnicalIndicators(BaseModel):
    """Technical analysis indicators."""
    # Price info
    current_price: float
    day_change: float
    day_change_percent: float
    
    # 52-week
    week_52_high: float
    week_52_low: float
    
    # RSI
    rsi: float
    rsi_signal: str  # "Overbought", "Oversold", "Neutral"
    
    # MACD
    macd_value: float
    macd_signal: float
    macd_histogram: float
    macd_trend: str  # "Bullish", "Bearish"
    
    # Moving Averages
    sma_20: float
    sma_50: float
    sma_200: float
    above_sma_20: bool
    above_sma_50: bool
    above_sma_200: bool
    
    # Bollinger Bands
    bollinger_upper: float
    bollinger_middle: float
    bollinger_lower: float
    bollinger_position: str  # "Overbought", "Oversold", "Neutral"
    
    # Volume
    volume: int
    avg_volume_20: int
    volume_signal: str  # "High", "Low", "Normal"
    
    # Support/Resistance
    support_level: float
    resistance_level: float
    
    # Overall
    technical_score: int  # 0-100
    technical_signal: str  # "Strong Buy", "Buy", "Neutral", "Sell", "Strong Sell"


# =============================================================================
# FUNDAMENTAL ANALYSIS
# =============================================================================

class FundamentalData(BaseModel):
    """Fundamental analysis data."""
    # Basic Info
    company_name: str
    sector: str
    industry: str
    market_cap: float
    market_cap_formatted: str  # "₹16.5 Lakh Cr"
    
    # Valuation
    pe_ratio: Optional[float]
    pb_ratio: Optional[float]
    ps_ratio: Optional[float]
    ev_ebitda: Optional[float]
    peg_ratio: Optional[float]
    
    # Per Share
    eps: Optional[float]
    book_value: Optional[float]
    
    # Profitability
    roe: Optional[float]
    roa: Optional[float]
    roce: Optional[float]
    net_profit_margin: Optional[float]
    operating_margin: Optional[float]
    
    # Growth (YoY)
    revenue_growth: Optional[float]
    profit_growth: Optional[float]
    eps_growth: Optional[float]
    
    # Debt
    debt_to_equity: Optional[float]
    current_ratio: Optional[float]
    interest_coverage: Optional[float]
    
    # Dividend
    dividend_yield: Optional[float]
    dividend_payout: Optional[float]
    
    # Overall
    fundamental_score: int  # 0-100
    valuation_signal: str  # "Undervalued", "Fairly Valued", "Overvalued"


# =============================================================================
# STOCK ANALYSIS RESPONSE
# =============================================================================

class StockAnalysisResponse(BaseModel):
    """Complete stock analysis response."""
    ticker: str
    name: str
    exchange: str
    
    # Technical
    technicals: Optional[TechnicalIndicators] = None
    
    # Fundamental
    fundamentals: Optional[FundamentalData] = None
    
    # AI Analysis
    ai_summary: str = Field(
        description="Claude's plain-language analysis"
    )
    
    # Recommendation
    recommendation: Recommendation
    target_price: Optional[float] = None
    stop_loss: Optional[float] = None
    risk_category: RiskCategory
    
    # Key Points
    strengths: List[str] = []
    weaknesses: List[str] = []
    opportunities: List[str] = []
    threats: List[str] = []
    
    # Timestamps
    data_timestamp: datetime
    analysis_timestamp: datetime


# =============================================================================
# RUMOR VERIFICATION RESPONSE
# =============================================================================

class WebSource(BaseModel):
    """A web source used in verification."""
    url: str
    title: str
    snippet: str
    credibility: str  # "High", "Medium", "Low"
    finding: str  # What was found from this source


class RumorVerificationResponse(BaseModel):
    """Response for rumor verification."""
    # Original rumor
    original_rumor: str
    ticker: str
    company_name: str
    
    # Verdict
    verdict: Verdict
    plausibility_score: int = Field(
        ge=0, le=100,
        description="0-100 score of how likely the rumor is true"
    )
    
    # Evidence
    supporting_evidence: List[str] = []
    contradicting_evidence: List[str] = []
    
    # Web Sources
    sources_checked: List[WebSource] = []
    
    # Analysis
    mathematical_analysis: Optional[str] = Field(
        default=None,
        description="Mathematical feasibility check (e.g., '₹500 target requires 3x growth')"
    )
    
    # Warnings
    scam_warning: bool = False
    scam_indicators: List[str] = []
    
    # Recommendation
    recommendation: str
    what_to_watch: List[str] = []
    
    # Full AI Response
    ai_response: str = Field(
        description="Full response in user's language (Hindi/English)"
    )


# =============================================================================
# IMPACT PREDICTION RESPONSE
# =============================================================================

class ImpactScenario(BaseModel):
    """A single impact scenario."""
    scenario_name: str  # "Small Deal", "Medium Deal", "Large Deal"
    price_impact_percent_low: float
    price_impact_percent_high: float
    new_price_low: float
    new_price_high: float
    probability: str  # "High", "Medium", "Low"


class ImpactPredictionResponse(BaseModel):
    """Response for impact prediction."""
    ticker: str
    company_name: str
    current_price: float
    
    # Event
    event_description: str
    event_type: str  # "Acquisition", "Split", "Dividend", etc.
    
    # Predictions
    scenarios: List[ImpactScenario]
    
    # Historical Reference
    similar_past_events: List[Dict[str, Any]] = []
    
    # Timeline
    expected_timeline: str  # "Immediate", "1 week", "1 month"
    
    # Risks
    could_go_negative: bool
    negative_scenarios: List[str] = []
    
    # AI Explanation
    ai_explanation: str


# =============================================================================
# INVESTMENT ADVICE RESPONSE
# =============================================================================

class PortfolioAllocation(BaseModel):
    """Single stock allocation in portfolio."""
    ticker: str
    name: str
    amount: float
    percentage: float
    reason: str


class InvestmentAdviceResponse(BaseModel):
    """Response for investment advice."""
    # User's profile summary
    capital: float
    risk_level: str
    investment_horizon: str
    experience_level: str
    
    # Style Recommendation
    recommended_style: str  # "SIP", "Lumpsum", "Mixed"
    fno_suitable: bool
    fno_reasoning: str
    
    # Portfolio
    suggested_portfolio: List[PortfolioAllocation]
    total_allocated: float
    cash_reserve: float
    
    # Expected Outcomes
    expected_return_conservative: float  # %
    expected_return_optimistic: float  # %
    expected_value_conservative: float  # ₹
    expected_value_optimistic: float  # ₹
    
    # Warnings
    warnings: List[str] = []
    
    # Action Plan
    action_plan: List[str] = []
    
    # AI Response
    ai_response: str


# =============================================================================
# CHAT RESPONSE (Main)
# =============================================================================

class ChatResponse(BaseModel):
    """Main chat response."""
    # Response type
    response_type: str  # "analysis", "verification", "advice", "education", "general"
    
    # The actual response text
    message: str
    
    # Structured data (if applicable)
    ticker_data: Optional[TickerResolutionResponse] = None
    analysis_data: Optional[StockAnalysisResponse] = None
    verification_data: Optional[RumorVerificationResponse] = None
    advice_data: Optional[InvestmentAdviceResponse] = None
    
    # Follow-up suggestions
    follow_up_questions: List[str] = []
    
    # Needs clarification?
    needs_clarification: bool = False
    clarification_options: List[str] = []
