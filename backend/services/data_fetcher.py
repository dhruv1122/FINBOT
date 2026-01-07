"""
Data Fetcher Service
====================
Fetches stock data from yfinance for NSE/BSE stocks.
This runs LOCALLY - no API costs.
"""

import yfinance as yf
import pandas as pd
from typing import Optional, Dict, Any, List
from datetime import datetime, timedelta
from dataclasses import dataclass
import logging

# Setup logging
logger = logging.getLogger(__name__)


@dataclass
class StockData:
    """Container for stock data."""
    ticker: str
    name: str
    exchange: str
    current_price: float
    previous_close: float
    day_open: float
    day_high: float
    day_low: float
    volume: int
    avg_volume: int
    market_cap: float
    pe_ratio: Optional[float]
    pb_ratio: Optional[float]
    eps: Optional[float]
    dividend_yield: Optional[float]
    week_52_high: float
    week_52_low: float
    sector: Optional[str]
    industry: Optional[str]
    history: pd.DataFrame  # Historical price data
    info: Dict[str, Any]  # Raw info from yfinance


class DataFetcher:
    """
    Fetches stock data from yfinance.
    Handles NSE (.NS) and BSE (.BO) suffixes.
    """
    
    def __init__(self, default_exchange: str = "NSE"):
        """
        Initialize the data fetcher.
        
        Args:
            default_exchange: Default exchange (NSE or BSE)
        """
        self.default_exchange = default_exchange
        self.suffix = ".NS" if default_exchange == "NSE" else ".BO"
    
    def _get_full_ticker(self, ticker: str) -> str:
        """
        Convert ticker to yfinance format with exchange suffix.
        
        Args:
            ticker: Raw ticker (e.g., "RELIANCE")
            
        Returns:
            Full ticker (e.g., "RELIANCE.NS")
        """
        ticker = ticker.upper().strip()
        
        # Already has suffix
        if ticker.endswith(".NS") or ticker.endswith(".BO"):
            return ticker
        
        # Add default suffix
        return f"{ticker}{self.suffix}"
    
    def get_stock_data(
        self, 
        ticker: str, 
        period: str = "1y"
    ) -> Optional[StockData]:
        """
        Fetch comprehensive stock data.
        
        Args:
            ticker: Stock ticker (e.g., "RELIANCE" or "RELIANCE.NS")
            period: History period (1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, max)
            
        Returns:
            StockData object or None if failed
        """
        full_ticker = self._get_full_ticker(ticker)
        
        try:
            stock = yf.Ticker(full_ticker)
            info = stock.info
            
            # Check if valid stock
            if not info or info.get("regularMarketPrice") is None:
                # Try BSE if NSE failed
                if full_ticker.endswith(".NS"):
                    full_ticker = ticker.replace(".NS", "") + ".BO"
                    stock = yf.Ticker(full_ticker)
                    info = stock.info
                    if not info or info.get("regularMarketPrice") is None:
                        logger.warning(f"Could not fetch data for {ticker}")
                        return None
            
            # Get historical data
            history = stock.history(period=period)
            
            if history.empty:
                logger.warning(f"No historical data for {ticker}")
                return None
            
            return StockData(
                ticker=ticker.upper().replace(".NS", "").replace(".BO", ""),
                name=info.get("longName", info.get("shortName", ticker)),
                exchange="NSE" if full_ticker.endswith(".NS") else "BSE",
                current_price=info.get("regularMarketPrice", info.get("currentPrice", 0)),
                previous_close=info.get("previousClose", 0),
                day_open=info.get("open", info.get("regularMarketOpen", 0)),
                day_high=info.get("dayHigh", info.get("regularMarketDayHigh", 0)),
                day_low=info.get("dayLow", info.get("regularMarketDayLow", 0)),
                volume=info.get("volume", info.get("regularMarketVolume", 0)),
                avg_volume=info.get("averageVolume", 0),
                market_cap=info.get("marketCap", 0),
                pe_ratio=info.get("trailingPE"),
                pb_ratio=info.get("priceToBook"),
                eps=info.get("trailingEps"),
                dividend_yield=info.get("dividendYield"),
                week_52_high=info.get("fiftyTwoWeekHigh", 0),
                week_52_low=info.get("fiftyTwoWeekLow", 0),
                sector=info.get("sector"),
                industry=info.get("industry"),
                history=history,
                info=info,
            )
            
        except Exception as e:
            logger.error(f"Error fetching data for {ticker}: {str(e)}")
            return None
    
    def get_price_history(
        self,
        ticker: str,
        period: str = "1y",
        interval: str = "1d"
    ) -> Optional[pd.DataFrame]:
        """
        Get price history for a stock.
        
        Args:
            ticker: Stock ticker
            period: History period
            interval: Data interval (1m, 5m, 15m, 30m, 1h, 1d, 1wk, 1mo)
            
        Returns:
            DataFrame with OHLCV data
        """
        full_ticker = self._get_full_ticker(ticker)
        
        try:
            stock = yf.Ticker(full_ticker)
            history = stock.history(period=period, interval=interval)
            return history
        except Exception as e:
            logger.error(f"Error fetching history for {ticker}: {str(e)}")
            return None
    
    def get_fundamentals(self, ticker: str) -> Optional[Dict[str, Any]]:
        """
        Get fundamental data for a stock.
        
        Args:
            ticker: Stock ticker
            
        Returns:
            Dictionary with fundamental data
        """
        full_ticker = self._get_full_ticker(ticker)
        
        try:
            stock = yf.Ticker(full_ticker)
            info = stock.info
            
            # Extract fundamental data
            fundamentals = {
                # Valuation
                "pe_ratio": info.get("trailingPE"),
                "forward_pe": info.get("forwardPE"),
                "pb_ratio": info.get("priceToBook"),
                "ps_ratio": info.get("priceToSalesTrailing12Months"),
                "peg_ratio": info.get("pegRatio"),
                "ev_ebitda": info.get("enterpriseToEbitda"),
                "ev_revenue": info.get("enterpriseToRevenue"),
                
                # Per Share
                "eps": info.get("trailingEps"),
                "forward_eps": info.get("forwardEps"),
                "book_value": info.get("bookValue"),
                
                # Profitability
                "profit_margin": info.get("profitMargins"),
                "operating_margin": info.get("operatingMargins"),
                "gross_margin": info.get("grossMargins"),
                "roe": info.get("returnOnEquity"),
                "roa": info.get("returnOnAssets"),
                
                # Growth
                "revenue_growth": info.get("revenueGrowth"),
                "earnings_growth": info.get("earningsGrowth"),
                "earnings_quarterly_growth": info.get("earningsQuarterlyGrowth"),
                
                # Debt
                "debt_to_equity": info.get("debtToEquity"),
                "current_ratio": info.get("currentRatio"),
                "quick_ratio": info.get("quickRatio"),
                
                # Dividend
                "dividend_yield": info.get("dividendYield"),
                "dividend_rate": info.get("dividendRate"),
                "payout_ratio": info.get("payoutRatio"),
                
                # Size
                "market_cap": info.get("marketCap"),
                "enterprise_value": info.get("enterpriseValue"),
                "total_revenue": info.get("totalRevenue"),
                "total_cash": info.get("totalCash"),
                "total_debt": info.get("totalDebt"),
                
                # Other
                "beta": info.get("beta"),
                "shares_outstanding": info.get("sharesOutstanding"),
                "float_shares": info.get("floatShares"),
                "held_by_insiders": info.get("heldPercentInsiders"),
                "held_by_institutions": info.get("heldPercentInstitutions"),
            }
            
            return fundamentals
            
        except Exception as e:
            logger.error(f"Error fetching fundamentals for {ticker}: {str(e)}")
            return None
    
    def get_dividends(self, ticker: str) -> Optional[pd.Series]:
        """Get dividend history."""
        full_ticker = self._get_full_ticker(ticker)
        try:
            stock = yf.Ticker(full_ticker)
            return stock.dividends
        except Exception as e:
            logger.error(f"Error fetching dividends for {ticker}: {str(e)}")
            return None
    
    def get_splits(self, ticker: str) -> Optional[pd.Series]:
        """Get stock split history."""
        full_ticker = self._get_full_ticker(ticker)
        try:
            stock = yf.Ticker(full_ticker)
            return stock.splits
        except Exception as e:
            logger.error(f"Error fetching splits for {ticker}: {str(e)}")
            return None
    
    def get_actions(self, ticker: str) -> Optional[pd.DataFrame]:
        """Get corporate actions (dividends + splits)."""
        full_ticker = self._get_full_ticker(ticker)
        try:
            stock = yf.Ticker(full_ticker)
            return stock.actions
        except Exception as e:
            logger.error(f"Error fetching actions for {ticker}: {str(e)}")
            return None
    
    def search_ticker(self, query: str) -> List[Dict[str, str]]:
        """
        Search for tickers matching a query.
        
        Args:
            query: Search query (company name or partial ticker)
            
        Returns:
            List of matching tickers with info
        """
        try:
            # yfinance search
            search = yf.Search(query)
            quotes = search.quotes if hasattr(search, 'quotes') else []
            
            results = []
            for quote in quotes:
                # Filter for Indian stocks
                symbol = quote.get("symbol", "")
                if symbol.endswith(".NS") or symbol.endswith(".BO"):
                    results.append({
                        "ticker": symbol.replace(".NS", "").replace(".BO", ""),
                        "full_ticker": symbol,
                        "name": quote.get("longname", quote.get("shortname", "")),
                        "exchange": "NSE" if symbol.endswith(".NS") else "BSE",
                        "type": quote.get("quoteType", ""),
                    })
            
            return results
            
        except Exception as e:
            logger.error(f"Error searching for {query}: {str(e)}")
            return []
    
    def get_multiple_stocks(
        self, 
        tickers: List[str], 
        period: str = "1y"
    ) -> Dict[str, Optional[StockData]]:
        """
        Fetch data for multiple stocks.
        
        Args:
            tickers: List of tickers
            period: History period
            
        Returns:
            Dictionary mapping ticker to StockData
        """
        results = {}
        for ticker in tickers:
            results[ticker] = self.get_stock_data(ticker, period)
        return results
    
    def get_index_data(self, index_symbol: str) -> Optional[Dict[str, Any]]:
        """
        Get index data (Nifty, Sensex, etc.)
        
        Args:
            index_symbol: Index symbol (e.g., "^NSEI" for Nifty 50)
            
        Returns:
            Dictionary with index data
        """
        try:
            index = yf.Ticker(index_symbol)
            info = index.info
            history = index.history(period="1d")
            
            return {
                "name": info.get("shortName", index_symbol),
                "current": info.get("regularMarketPrice", 0),
                "previous_close": info.get("previousClose", 0),
                "change": info.get("regularMarketChange", 0),
                "change_percent": info.get("regularMarketChangePercent", 0),
                "day_high": info.get("dayHigh", 0),
                "day_low": info.get("dayLow", 0),
                "week_52_high": info.get("fiftyTwoWeekHigh", 0),
                "week_52_low": info.get("fiftyTwoWeekLow", 0),
            }
            
        except Exception as e:
            logger.error(f"Error fetching index {index_symbol}: {str(e)}")
            return None


# =============================================================================
# UTILITY FUNCTIONS
# =============================================================================

def format_market_cap(value: float) -> str:
    """
    Format market cap in Indian style (Lakhs, Crores).
    
    Args:
        value: Market cap in raw number
        
    Returns:
        Formatted string (e.g., "₹16.5 Lakh Cr")
    """
    if value is None or value == 0:
        return "N/A"
    
    if value >= 1e12:  # Lakh Crore
        return f"₹{value/1e12:.2f} Lakh Cr"
    elif value >= 1e9:  # Thousand Crore
        return f"₹{value/1e9:.2f} K Cr"
    elif value >= 1e7:  # Crore
        return f"₹{value/1e7:.2f} Cr"
    elif value >= 1e5:  # Lakh
        return f"₹{value/1e5:.2f} L"
    else:
        return f"₹{value:,.0f}"


def format_volume(value: int) -> str:
    """Format volume in readable format."""
    if value is None or value == 0:
        return "N/A"
    
    if value >= 1e7:
        return f"{value/1e7:.2f} Cr"
    elif value >= 1e5:
        return f"{value/1e5:.2f} L"
    elif value >= 1e3:
        return f"{value/1e3:.2f} K"
    else:
        return str(value)
