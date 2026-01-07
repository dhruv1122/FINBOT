"""
Request Models
==============
Pydantic models for API request validation.
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from enum import Enum


class TimeFrame(str, Enum):
    """Timeframes for historical data."""
    ONE_DAY = "1d"
    FIVE_DAYS = "5d"
    ONE_MONTH = "1mo"
    THREE_MONTHS = "3mo"
    SIX_MONTHS = "6mo"
    ONE_YEAR = "1y"
    TWO_YEARS = "2y"
    FIVE_YEARS = "5y"
    TEN_YEARS = "10y"
    MAX = "max"


class RiskLevel(str, Enum):
    """User's risk tolerance."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class InvestmentStyle(str, Enum):
    """Investment styles."""
    SIP = "sip"
    LUMPSUM = "lumpsum"
    INTRADAY = "intraday"
    SWING = "swing"
    LONG_TERM = "long_term"
    F_AND_O = "f_and_o"


# =============================================================================
# CHAT / MAIN REQUEST
# =============================================================================

class ChatRequest(BaseModel):
    """
    Main request model for chat/query interface.
    User types anything in natural language.
    """
    message: str = Field(
        ...,
        description="User's message in Hindi/English/Hinglish",
        examples=[
            "WhatsApp pe aaya ki TCS bonus de raha hai",
            "Is Reliance a good buy?",
            "Mere paas 2 lakh hai, kahan invest karun?",
        ]
    )
    
    # Optional context from previous messages
    conversation_history: Optional[List[dict]] = Field(
        default=None,
        description="Previous messages in the conversation"
    )


# =============================================================================
# RUMOR VERIFICATION
# =============================================================================

class RumorRequest(BaseModel):
    """
    Request to verify a specific rumor/tip.
    """
    rumor: str = Field(
        ...,
        description="The rumor or tip to verify",
        examples=[
            "TCS is giving 1:1 bonus shares",
            "Adani stocks will crash next week",
            "Zomato is acquiring Swiggy",
        ]
    )
    
    # Optional: If user already knows the ticker
    ticker: Optional[str] = Field(
        default=None,
        description="Stock ticker if known (e.g., TCS, RELIANCE)"
    )
    
    # Whether to search the web
    search_web: bool = Field(
        default=True,
        description="Whether to search internet for verification"
    )


# =============================================================================
# STOCK ANALYSIS
# =============================================================================

class AnalysisRequest(BaseModel):
    """
    Request for stock analysis.
    """
    ticker: str = Field(
        ...,
        description="Stock ticker (e.g., RELIANCE, TCS)"
    )
    
    timeframe: TimeFrame = Field(
        default=TimeFrame.ONE_YEAR,
        description="Timeframe for historical analysis"
    )
    
    include_technicals: bool = Field(
        default=True,
        description="Include technical analysis (RSI, MACD, etc.)"
    )
    
    include_fundamentals: bool = Field(
        default=True,
        description="Include fundamental analysis (P/E, ROE, etc.)"
    )
    
    include_news: bool = Field(
        default=True,
        description="Include recent news and sentiment"
    )


# =============================================================================
# IMPACT PREDICTION
# =============================================================================

class ImpactRequest(BaseModel):
    """
    Request to predict impact of an event on stock price.
    """
    ticker: str = Field(
        ...,
        description="Stock ticker"
    )
    
    event: str = Field(
        ...,
        description="The hypothetical event",
        examples=[
            "acquires a tech company",
            "announces stock split",
            "CEO resigns",
            "gets government contract",
        ]
    )
    
    event_size: Optional[str] = Field(
        default=None,
        description="Size/magnitude of event if applicable",
        examples=["₹5000 crore deal", "1:1 split", "₹10000 crore contract"]
    )


# =============================================================================
# INVESTMENT ADVICE
# =============================================================================

class InvestmentAdviceRequest(BaseModel):
    """
    Request for personalized investment advice.
    """
    capital: float = Field(
        ...,
        description="Available capital in INR",
        examples=[100000, 500000, 1000000]
    )
    
    risk_level: RiskLevel = Field(
        default=RiskLevel.MEDIUM,
        description="User's risk tolerance"
    )
    
    investment_horizon_years: float = Field(
        default=3.0,
        description="Investment horizon in years"
    )
    
    experience_years: float = Field(
        default=0,
        description="Years of stock market experience"
    )
    
    monthly_income: Optional[float] = Field(
        default=None,
        description="Monthly income (for SIP recommendations)"
    )
    
    existing_holdings: Optional[List[str]] = Field(
        default=None,
        description="List of stocks already held"
    )
    
    preferred_sectors: Optional[List[str]] = Field(
        default=None,
        description="Preferred sectors if any"
    )
    
    avoid_sectors: Optional[List[str]] = Field(
        default=None,
        description="Sectors to avoid"
    )
    
    interested_in_fno: bool = Field(
        default=False,
        description="Whether user is interested in F&O"
    )


# =============================================================================
# COMPARISON
# =============================================================================

class CompareRequest(BaseModel):
    """
    Request to compare multiple stocks.
    """
    tickers: List[str] = Field(
        ...,
        description="List of tickers to compare",
        min_length=2,
        max_length=5,
        examples=[["TCS", "INFY"], ["HDFCBANK", "ICICIBANK", "SBIN"]]
    )
    
    comparison_type: str = Field(
        default="full",
        description="Type of comparison: 'full', 'technical', 'fundamental', 'valuation'"
    )


# =============================================================================
# EDUCATION
# =============================================================================

class ExplainRequest(BaseModel):
    """
    Request to explain a financial term or concept.
    """
    term: str = Field(
        ...,
        description="The term to explain",
        examples=["P/E ratio", "RSI", "MACD", "F&O", "SIP", "mutual fund"]
    )
    
    language: str = Field(
        default="hinglish",
        description="Preferred language: 'hindi', 'english', 'hinglish'"
    )
    
    detail_level: str = Field(
        default="simple",
        description="Detail level: 'simple', 'detailed', 'expert'"
    )


# =============================================================================
# SCREENER
# =============================================================================

class ScreenerRequest(BaseModel):
    """
    Request to screen/filter stocks based on criteria.
    """
    sector: Optional[str] = Field(
        default=None,
        description="Filter by sector"
    )
    
    min_market_cap: Optional[float] = Field(
        default=None,
        description="Minimum market cap in crores"
    )
    
    max_pe_ratio: Optional[float] = Field(
        default=None,
        description="Maximum P/E ratio"
    )
    
    min_dividend_yield: Optional[float] = Field(
        default=None,
        description="Minimum dividend yield %"
    )
    
    min_roe: Optional[float] = Field(
        default=None,
        description="Minimum ROE %"
    )
    
    rsi_below: Optional[float] = Field(
        default=None,
        description="RSI below this value (oversold)"
    )
    
    rsi_above: Optional[float] = Field(
        default=None,
        description="RSI above this value (overbought)"
    )
    
    above_200_dma: Optional[bool] = Field(
        default=None,
        description="Trading above 200-day moving average"
    )
    
    limit: int = Field(
        default=10,
        description="Maximum number of results"
    )
