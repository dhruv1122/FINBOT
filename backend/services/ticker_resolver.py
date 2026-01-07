"""
Ticker Resolver Service
=======================
Resolves company names from natural language to stock tickers.
Handles ambiguous cases by returning multiple options.
"""

import re
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass
from difflib import SequenceMatcher
import logging

import sys
sys.path.append('..')

from data.indian_companies import ALL_COMPANIES, ALIAS_MAP, search_companies
from config import SECTORS, CONGLOMERATES
from services.data_fetcher import DataFetcher, format_market_cap

logger = logging.getLogger(__name__)


@dataclass
class TickerMatch:
    """A single ticker match."""
    ticker: str
    name: str
    sector: str
    exchange: str
    match_type: str  # "exact", "alias", "fuzzy", "search"
    confidence: float  # 0.0 to 1.0
    market_cap: Optional[float] = None
    market_cap_formatted: Optional[str] = None
    current_price: Optional[float] = None


@dataclass
class ResolutionResult:
    """Result of ticker resolution."""
    success: bool
    single_match: bool
    selected_ticker: Optional[str]
    matches: List[TickerMatch]
    needs_clarification: bool
    clarification_message: Optional[str]
    original_query: str


class TickerResolver:
    """
    Resolves company names to stock tickers.
    
    Resolution priority:
    1. Exact ticker match (e.g., "TCS" → TCS)
    2. Alias match (e.g., "Infosys" → INFY)
    3. Fuzzy match (e.g., "Relianse" → RELIANCE)
    4. yfinance search (for unknown companies)
    
    If multiple matches found, asks user to clarify.
    """
    
    def __init__(self):
        self.data_fetcher = DataFetcher()
        self.alias_map = ALIAS_MAP
        self.companies = ALL_COMPANIES
        self.sectors = SECTORS
        self.conglomerates = CONGLOMERATES
    
    def resolve(self, query: str, fetch_prices: bool = True) -> ResolutionResult:
        """
        Resolve a company name/ticker query.
        
        Args:
            query: User's input (company name, ticker, or description)
            fetch_prices: Whether to fetch current prices (slower but more info)
            
        Returns:
            ResolutionResult with matches and clarification info
        """
        query = query.strip()
        original_query = query
        query_lower = query.lower()
        
        matches = []
        
        # =====================================================================
        # STEP 1: Check for sector/group references
        # =====================================================================
        sector_stocks = self._check_sector_reference(query_lower)
        if sector_stocks:
            # Return all stocks in the sector
            for ticker in sector_stocks[:10]:  # Limit to 10
                match = self._create_match(ticker, "sector", 0.9)
                if match:
                    matches.append(match)
            
            return ResolutionResult(
                success=True,
                single_match=False,
                selected_ticker=None,
                matches=matches,
                needs_clarification=True,
                clarification_message=f"Found multiple stocks in this sector/group. Which one do you mean?",
                original_query=original_query
            )
        
        # =====================================================================
        # STEP 2: Exact ticker match
        # =====================================================================
        ticker_upper = query.upper().replace(".NS", "").replace(".BO", "")
        if ticker_upper in self.companies:
            match = self._create_match(ticker_upper, "exact", 1.0, fetch_prices)
            if match:
                return ResolutionResult(
                    success=True,
                    single_match=True,
                    selected_ticker=ticker_upper,
                    matches=[match],
                    needs_clarification=False,
                    clarification_message=None,
                    original_query=original_query
                )
        
        # =====================================================================
        # STEP 3: Alias match
        # =====================================================================
        if query_lower in self.alias_map:
            ticker = self.alias_map[query_lower]
            match = self._create_match(ticker, "alias", 0.95, fetch_prices)
            if match:
                return ResolutionResult(
                    success=True,
                    single_match=True,
                    selected_ticker=ticker,
                    matches=[match],
                    needs_clarification=False,
                    clarification_message=None,
                    original_query=original_query
                )
        
        # =====================================================================
        # STEP 4: Partial alias match
        # =====================================================================
        partial_matches = []
        for alias, ticker in self.alias_map.items():
            if query_lower in alias or alias in query_lower:
                if ticker not in [m[0] for m in partial_matches]:
                    similarity = SequenceMatcher(None, query_lower, alias).ratio()
                    partial_matches.append((ticker, similarity))
        
        # Sort by similarity
        partial_matches.sort(key=lambda x: x[1], reverse=True)
        
        if partial_matches:
            # If one match is significantly better, auto-select
            if len(partial_matches) == 1 or (
                len(partial_matches) > 1 and 
                partial_matches[0][1] - partial_matches[1][1] > 0.3
            ):
                ticker = partial_matches[0][0]
                match = self._create_match(ticker, "alias", partial_matches[0][1], fetch_prices)
                if match:
                    return ResolutionResult(
                        success=True,
                        single_match=True,
                        selected_ticker=ticker,
                        matches=[match],
                        needs_clarification=False,
                        clarification_message=None,
                        original_query=original_query
                    )
            else:
                # Multiple close matches - need clarification
                for ticker, similarity in partial_matches[:5]:
                    match = self._create_match(ticker, "alias", similarity, fetch_prices)
                    if match:
                        matches.append(match)
                
                if matches:
                    return ResolutionResult(
                        success=True,
                        single_match=False,
                        selected_ticker=None,
                        matches=matches,
                        needs_clarification=True,
                        clarification_message=self._generate_clarification_message(matches),
                        original_query=original_query
                    )
        
        # =====================================================================
        # STEP 5: Fuzzy search in company names
        # =====================================================================
        fuzzy_matches = self._fuzzy_search(query_lower)
        
        if fuzzy_matches:
            if len(fuzzy_matches) == 1 and fuzzy_matches[0][1] > 0.8:
                # Single high-confidence match
                ticker = fuzzy_matches[0][0]
                match = self._create_match(ticker, "fuzzy", fuzzy_matches[0][1], fetch_prices)
                if match:
                    return ResolutionResult(
                        success=True,
                        single_match=True,
                        selected_ticker=ticker,
                        matches=[match],
                        needs_clarification=False,
                        clarification_message=None,
                        original_query=original_query
                    )
            else:
                # Multiple matches
                for ticker, similarity in fuzzy_matches[:5]:
                    match = self._create_match(ticker, "fuzzy", similarity, fetch_prices)
                    if match:
                        matches.append(match)
                
                if len(matches) == 1:
                    return ResolutionResult(
                        success=True,
                        single_match=True,
                        selected_ticker=matches[0].ticker,
                        matches=matches,
                        needs_clarification=False,
                        clarification_message=None,
                        original_query=original_query
                    )
                elif matches:
                    return ResolutionResult(
                        success=True,
                        single_match=False,
                        selected_ticker=None,
                        matches=matches,
                        needs_clarification=True,
                        clarification_message=self._generate_clarification_message(matches),
                        original_query=original_query
                    )
        
        # =====================================================================
        # STEP 6: yfinance search (last resort)
        # =====================================================================
        yf_results = self.data_fetcher.search_ticker(query)
        
        if yf_results:
            for result in yf_results[:5]:
                ticker = result.get("ticker", "")
                if ticker:
                    match = self._create_match(
                        ticker, 
                        "search", 
                        0.7,
                        fetch_prices
                    )
                    if match:
                        matches.append(match)
            
            if len(matches) == 1:
                return ResolutionResult(
                    success=True,
                    single_match=True,
                    selected_ticker=matches[0].ticker,
                    matches=matches,
                    needs_clarification=False,
                    clarification_message=None,
                    original_query=original_query
                )
            elif matches:
                return ResolutionResult(
                    success=True,
                    single_match=False,
                    selected_ticker=None,
                    matches=matches,
                    needs_clarification=True,
                    clarification_message=self._generate_clarification_message(matches),
                    original_query=original_query
                )
        
        # =====================================================================
        # STEP 7: No matches found
        # =====================================================================
        return ResolutionResult(
            success=False,
            single_match=False,
            selected_ticker=None,
            matches=[],
            needs_clarification=True,
            clarification_message=f"I couldn't find any stock matching '{original_query}'. Could you please provide the exact ticker symbol or company name?",
            original_query=original_query
        )
    
    def _check_sector_reference(self, query: str) -> Optional[List[str]]:
        """Check if query refers to a sector or conglomerate."""
        
        # Check sectors
        sector_keywords = {
            "it sector": "IT",
            "it stocks": "IT",
            "tech stocks": "IT",
            "technology": "IT",
            "banking sector": "BANKING",
            "bank stocks": "BANKING",
            "banks": "BANKING",
            "pharma sector": "PHARMA",
            "pharma stocks": "PHARMA",
            "pharmaceutical": "PHARMA",
            "auto sector": "AUTO",
            "auto stocks": "AUTO",
            "automobile": "AUTO",
            "fmcg sector": "FMCG",
            "fmcg stocks": "FMCG",
            "metal sector": "METAL",
            "metal stocks": "METAL",
            "metals": "METAL",
        }
        
        for keyword, sector in sector_keywords.items():
            if keyword in query:
                return self.sectors.get(sector, {}).get("stocks", [])
        
        # Check conglomerates
        conglomerate_keywords = {
            "tata group": "TATA",
            "tata stocks": "TATA",
            "all tata": "TATA",
            "adani group": "ADANI",
            "adani stocks": "ADANI",
            "all adani": "ADANI",
            "reliance group": "RELIANCE",
            "ambani": "RELIANCE",
            "bajaj group": "BAJAJ",
            "bajaj stocks": "BAJAJ",
            "mahindra group": "MAHINDRA",
            "birla group": "BIRLA",
            "aditya birla": "BIRLA",
        }
        
        for keyword, group in conglomerate_keywords.items():
            if keyword in query:
                return self.conglomerates.get(group, {}).get("stocks", [])
        
        return None
    
    def _create_match(
        self, 
        ticker: str, 
        match_type: str, 
        confidence: float,
        fetch_price: bool = False
    ) -> Optional[TickerMatch]:
        """Create a TickerMatch object for a ticker."""
        try:
            company_info = self.companies.get(ticker, {})
            
            name = company_info.get("name", ticker)
            sector = company_info.get("sector", "Unknown")
            
            market_cap = None
            market_cap_formatted = None
            current_price = None
            
            if fetch_price:
                stock_data = self.data_fetcher.get_stock_data(ticker, period="1d")
                if stock_data:
                    market_cap = stock_data.market_cap
                    market_cap_formatted = format_market_cap(market_cap)
                    current_price = stock_data.current_price
            
            return TickerMatch(
                ticker=ticker,
                name=name,
                sector=sector,
                exchange="NSE",
                match_type=match_type,
                confidence=confidence,
                market_cap=market_cap,
                market_cap_formatted=market_cap_formatted,
                current_price=current_price
            )
        except Exception as e:
            logger.error(f"Error creating match for {ticker}: {e}")
            return None
    
    def _fuzzy_search(self, query: str) -> List[Tuple[str, float]]:
        """Perform fuzzy search on company names."""
        results = []
        
        for ticker, info in self.companies.items():
            name = info.get("name", "").lower()
            
            # Check similarity with company name
            similarity = SequenceMatcher(None, query, name).ratio()
            
            # Also check with ticker
            ticker_similarity = SequenceMatcher(None, query, ticker.lower()).ratio()
            
            # Take the best match
            best_similarity = max(similarity, ticker_similarity)
            
            if best_similarity > 0.4:  # Threshold
                results.append((ticker, best_similarity))
        
        # Sort by similarity descending
        results.sort(key=lambda x: x[1], reverse=True)
        
        return results[:10]
    
    def _generate_clarification_message(self, matches: List[TickerMatch]) -> str:
        """Generate a user-friendly clarification message."""
        lines = ["I found multiple stocks matching your query:\n"]
        
        for i, match in enumerate(matches, 1):
            price_str = f" (₹{match.current_price:,.2f})" if match.current_price else ""
            cap_str = f" • {match.market_cap_formatted}" if match.market_cap_formatted else ""
            lines.append(
                f"{i}. **{match.ticker}** - {match.name}\n"
                f"   {match.sector}{cap_str}{price_str}\n"
            )
        
        lines.append("\nWhich one did you mean? (Reply with the number or ticker)")
        
        return "".join(lines)
    
    def extract_companies_from_text(self, text: str) -> List[str]:
        """
        Extract potential company names from natural language text.
        Used before resolution to identify what companies are mentioned.
        
        Args:
            text: Natural language text
            
        Returns:
            List of potential company names/tickers found
        """
        found = []
        text_lower = text.lower()
        
        # Check for known aliases
        for alias in self.alias_map.keys():
            if alias in text_lower:
                ticker = self.alias_map[alias]
                if ticker not in found:
                    found.append(ticker)
        
        # Check for ticker-like patterns (2-15 uppercase letters)
        ticker_pattern = r'\b[A-Z]{2,15}\b'
        potential_tickers = re.findall(ticker_pattern, text)
        
        for ticker in potential_tickers:
            if ticker in self.companies and ticker not in found:
                found.append(ticker)
        
        return found


# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def resolve_ticker(query: str) -> ResolutionResult:
    """Convenience function to resolve a ticker."""
    resolver = TickerResolver()
    return resolver.resolve(query)


def extract_tickers(text: str) -> List[str]:
    """Convenience function to extract tickers from text."""
    resolver = TickerResolver()
    return resolver.extract_companies_from_text(text)
