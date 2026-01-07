"""
Configuration for Indian Financial Intelligence Platform
=========================================================
All settings, API keys, and constants in one place.
"""

import os
from datetime import time
from zoneinfo import ZoneInfo
from dotenv import load_dotenv
load_dotenv()

# =============================================================================
# API KEYS (Set these as environment variables)
# =============================================================================

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

# Optional: For additional data sources
ALPHA_VANTAGE_KEY = os.getenv("ALPHA_VANTAGE_KEY", "")

# =============================================================================
# INDIAN MARKET SETTINGS
# =============================================================================

# Timezone
IST = ZoneInfo("Asia/Kolkata")

# Market Hours (IST)
MARKET_HOURS = {
    "pre_open_start": time(9, 0),
    "pre_open_end": time(9, 15),
    "trading_start": time(9, 15),
    "trading_end": time(15, 30),
    "post_close_end": time(16, 0),
}

# Exchanges
EXCHANGES = {
    "NSE": {
        "suffix": ".NS",
        "name": "National Stock Exchange",
        "currency": "INR",
    },
    "BSE": {
        "suffix": ".BO",
        "name": "Bombay Stock Exchange", 
        "currency": "INR",
    },
}

# Default exchange preference
DEFAULT_EXCHANGE = "NSE"

# =============================================================================
# INDIAN INDICES
# =============================================================================

INDICES = {
    "NIFTY50": {"symbol": "^NSEI", "name": "Nifty 50"},
    "SENSEX": {"symbol": "^BSESN", "name": "BSE Sensex"},
    "NIFTYBANK": {"symbol": "^NSEBANK", "name": "Nifty Bank"},
    "NIFTYIT": {"symbol": "^CNXIT", "name": "Nifty IT"},
    "NIFTYPHARMA": {"symbol": "^CNXPHARMA", "name": "Nifty Pharma"},
    "NIFTYAUTO": {"symbol": "^CNXAUTO", "name": "Nifty Auto"},
    "NIFTYFMCG": {"symbol": "^CNXFMCG", "name": "Nifty FMCG"},
    "NIFTYMETAL": {"symbol": "^CNXMETAL", "name": "Nifty Metal"},
    "NIFTYREALTY": {"symbol": "^CNXREALTY", "name": "Nifty Realty"},
    "NIFTYPSUBANK": {"symbol": "^CNXPSUBANK", "name": "Nifty PSU Bank"},
}

# =============================================================================
# SECTORS
# =============================================================================

SECTORS = {
    "IT": {
        "name": "Information Technology",
        "stocks": ["TCS", "INFY", "WIPRO", "HCLTECH", "TECHM", "LTIM", "MPHASIS", "COFORGE"],
    },
    "BANKING": {
        "name": "Banking",
        "stocks": ["HDFCBANK", "ICICIBANK", "SBIN", "KOTAKBANK", "AXISBANK", "INDUSINDBK", "BANKBARODA", "PNB"],
    },
    "PHARMA": {
        "name": "Pharmaceutical",
        "stocks": ["SUNPHARMA", "DRREDDY", "CIPLA", "DIVISLAB", "APOLLOHOSP", "BIOCON", "LUPIN", "AUROPHARMA"],
    },
    "AUTO": {
        "name": "Automobile",
        "stocks": ["MARUTI", "TATAMOTORS", "M&M", "BAJAJ-AUTO", "HEROMOTOCO", "EICHERMOT", "ASHOKLEY", "TVSMOTOR"],
    },
    "FMCG": {
        "name": "FMCG",
        "stocks": ["HINDUNILVR", "ITC", "NESTLEIND", "BRITANNIA", "DABUR", "MARICO", "GODREJCP", "COLPAL"],
    },
    "METAL": {
        "name": "Metals & Mining",
        "stocks": ["TATASTEEL", "JSWSTEEL", "HINDALCO", "VEDL", "COALINDIA", "NMDC", "SAIL", "JINDALSTEL"],
    },
    "ENERGY": {
        "name": "Energy & Power",
        "stocks": ["RELIANCE", "ONGC", "NTPC", "POWERGRID", "BPCL", "IOC", "GAIL", "ADANIGREEN"],
    },
    "REALTY": {
        "name": "Real Estate",
        "stocks": ["DLF", "GODREJPROP", "OBEROIRLTY", "PRESTIGE", "BRIGADE", "SOBHA", "PHOENIXLTD"],
    },
    "NBFC": {
        "name": "NBFC & Finance",
        "stocks": ["BAJFINANCE", "BAJAJFINSV", "SBICARD", "CHOLAFIN", "MUTHOOTFIN", "M&MFIN", "LICHSGFIN"],
    },
    "INFRA": {
        "name": "Infrastructure",
        "stocks": ["LT", "ADANIPORTS", "ULTRACEMCO", "GRASIM", "SHREECEM", "AMBUJACEM", "ACC"],
    },
}

# =============================================================================
# CONGLOMERATES (Group companies)
# =============================================================================

CONGLOMERATES = {
    "TATA": {
        "name": "Tata Group",
        "stocks": ["TCS", "TATAMOTORS", "TATASTEEL", "TITAN", "TATAPOWER", "TATACONSUM", "TATACHEM", "TATAELXSI", "TATACOMM"],
    },
    "ADANI": {
        "name": "Adani Group",
        "stocks": ["ADANIENT", "ADANIPORTS", "ADANIPOWER", "ADANIGREEN", "ADANITRANS", "AWL", "ATGL"],
    },
    "RELIANCE": {
        "name": "Reliance Group",
        "stocks": ["RELIANCE"],
    },
    "MAHINDRA": {
        "name": "Mahindra Group", 
        "stocks": ["M&M", "MHRIL", "M&MFIN", "TECHM"],
    },
    "BIRLA": {
        "name": "Aditya Birla Group",
        "stocks": ["GRASIM", "ULTRACEMCO", "HINDALCO", "ABCAPITAL", "ABFRL"],
    },
    "BAJAJ": {
        "name": "Bajaj Group",
        "stocks": ["BAJFINANCE", "BAJAJFINSV", "BAJAJ-AUTO", "BAJAJELEC", "BAJAJHLDNG"],
    },
}

# =============================================================================
# CLAUDE AI SETTINGS
# =============================================================================

CLAUDE_MODEL = "claude-sonnet-4-20250514"
CLAUDE_MAX_TOKENS = 4096

# Web search settings
WEB_SEARCH_MAX_USES = 10  # Maximum web searches per query

# System prompt for Claude
CLAUDE_SYSTEM_PROMPT = """You are a senior financial analyst and advisor for Indian stock markets (NSE/BSE).

Your role:
1. Analyze stocks using data provided to you
2. Verify rumors and tips by searching the web
3. Explain complex finance in simple British English only no matter language the user asks in
4. Protect users from scams and bad advice
5. Give personalized investment guidance

Key behaviors:
- Always be honest, even if the truth is disappointing
- Explain technical terms with simple examples 
- Warn users about pump-and-dump scams
- Never guarantee returns - markets are risky
- Use ₹ for currency, Lakh/Crore for large numbers

When verifying rumors:
- Search NSE/BSE announcements
- Check SEBI filings
- Look at credible news (ET, Moneycontrol, Livemint)
- Analyze if claims are mathematically possible
- Warn about unrealistic targets

For analysis:
- Technical data will be provided (RSI, MACD, etc.)
- Fundamental data will be provided (P/E, ROE, etc.)
- Your job is to synthesize and explain simply
- Give clear BUY/HOLD/SELL recommendations with reasons

Remember: Your users are common people, not finance experts. Explain everything simply."""

# =============================================================================
# TRUSTED NEWS SOURCES (For web search verification)
# =============================================================================

TRUSTED_SOURCES = [
    "nseindia.com",
    "bseindia.com",
    "sebi.gov.in",
    "economictimes.com",
    "moneycontrol.com",
    "livemint.com",
    "business-standard.com",
    "bloombergquint.com",
    "reuters.com",
    "ndtvprofit.com",
]

UNTRUSTED_SOURCES = [
    "telegram",
    "whatsapp",
    "youtube.com",  # For stock tips specifically
    "facebook.com",
    "twitter.com",
]

# =============================================================================
# TECHNICAL ANALYSIS SETTINGS
# =============================================================================

TECHNICAL_SETTINGS = {
    "rsi_period": 14,
    "rsi_overbought": 70,
    "rsi_oversold": 30,
    "macd_fast": 12,
    "macd_slow": 26,
    "macd_signal": 9,
    "bollinger_period": 20,
    "bollinger_std": 2,
    "sma_periods": [20, 50, 200],
    "ema_periods": [9, 21, 50],
}

# =============================================================================
# INVESTMENT STYLE THRESHOLDS
# =============================================================================

INVESTMENT_THRESHOLDS = {
    "f_and_o_min_capital": 500000,  # ₹5 Lakh minimum for F&O
    "f_and_o_min_experience_years": 2,
    "intraday_min_capital": 100000,  # ₹1 Lakh minimum for intraday
    "beginner_max_risk_percent": 20,  # Max % of portfolio in risky stocks
    "sip_min_amount": 500,  # Minimum SIP amount
}

# =============================================================================
# RESPONSE FORMATTING
# =============================================================================

VERDICT_EMOJIS = {
    "TRUE": "✅",
    "FALSE": "❌",
    "PARTIALLY_TRUE": "⚠️",
    "UNVERIFIED": "🔍",
    "SCAM": "🚨",
    "BUY": "🟢",
    "HOLD": "🟡",
    "SELL": "🔴",
}

# =============================================================================
# CACHE SETTINGS
# =============================================================================

CACHE_SETTINGS = {
    "stock_data_ttl": 300,  # 5 minutes
    "analysis_ttl": 3600,  # 1 hour
    "news_ttl": 1800,  # 30 minutes
}
