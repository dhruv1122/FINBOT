"""
Claude AI Service
==================
The brain of the application - handles all Claude API interactions.
Includes web search for rumor verification.

THIS IS WHERE API COSTS OCCUR.
"""

import anthropic
import json
import logging
from typing import Dict, Any, Optional, List
from dataclasses import dataclass

from config import (
    ANTHROPIC_API_KEY,
    CLAUDE_MODEL,
    CLAUDE_MAX_TOKENS,
    CLAUDE_SYSTEM_PROMPT,
    WEB_SEARCH_MAX_USES,
    TRUSTED_SOURCES,
)

logger = logging.getLogger(__name__)


@dataclass
class ClaudeResponse:
    """Response from Claude API."""
    success: bool
    message: str
    web_searches_used: int
    sources: List[Dict[str, str]]
    raw_response: Optional[Dict] = None
    error: Optional[str] = None


class ClaudeAI:
    """
    Claude AI service for intelligent analysis and web search.
    
    This class handles:
    1. Natural language understanding
    2. Web search for verification
    3. Analysis synthesis
    4. Response generation in Hindi/English
    """
    
    def __init__(self, api_key: str = None):
        """Initialize Claude client."""
        self.api_key = api_key or ANTHROPIC_API_KEY
        
        if not self.api_key:
            logger.warning(
                "ANTHROPIC_API_KEY not set. "
                "Claude AI features will not work until key is provided."
            )
            self.client = None
        else:
            self.client = anthropic.Anthropic(api_key=self.api_key)
        
        self.model = CLAUDE_MODEL
        self.max_tokens = CLAUDE_MAX_TOKENS
        self.system_prompt = CLAUDE_SYSTEM_PROMPT
    
    # =========================================================================
    # MAIN CHAT FUNCTION
    # =========================================================================
    
    def chat(
        self,
        message: str,
        context: Optional[Dict[str, Any]] = None,
        enable_web_search: bool = True,
        conversation_history: Optional[List[Dict]] = None
    ) -> ClaudeResponse:
        """
        Send a message to Claude and get a response.
        
        Args:
            message: User's message
            context: Additional context (stock data, analysis results, etc.)
            enable_web_search: Whether to enable web search tool
            conversation_history: Previous messages for context
            
        Returns:
            ClaudeResponse with the result
        """
        # Check if client is initialized
        if not self.client:
            return ClaudeResponse(
                success=False,
                message="Claude AI is not configured. Please set ANTHROPIC_API_KEY environment variable.",
                web_searches_used=0,
                sources=[],
                error="API key not set"
            )
        
        try:
            # Build messages
            messages = []
            
            # Add conversation history if provided
            if conversation_history:
                messages.extend(conversation_history)
            
            # Build the user message with context
            user_content = message
            if context:
                user_content = self._build_context_message(message, context)
            
            messages.append({
                "role": "user",
                "content": user_content
            })
            
            # Build tools list
            tools = []
            if enable_web_search:
                tools.append({
                    "type": "web_search_20250305",
                    "name": "web_search",
                    "max_uses": WEB_SEARCH_MAX_USES
                })
            
            # Make API call
            response = self.client.messages.create(
                model=self.model,
                max_tokens=self.max_tokens,
                system=self.system_prompt,
                **({"tools": tools} if tools else {}),
                messages=messages
            )
            
            # Parse response
            return self._parse_response(response)
            
        except anthropic.APIError as e:
            logger.error(f"Claude API error: {e}")
            return ClaudeResponse(
                success=False,
                message="Sorry, there was an error connecting to the AI service.",
                web_searches_used=0,
                sources=[],
                error=str(e)
            )
        except Exception as e:
            logger.error(f"Error in Claude chat: {e}")
            return ClaudeResponse(
                success=False,
                message="An unexpected error occurred.",
                web_searches_used=0,
                sources=[],
                error=str(e)
            )
    
    # =========================================================================
    # SPECIALIZED FUNCTIONS
    # =========================================================================
    
    def verify_rumor(
        self,
        rumor: str,
        ticker: str,
        company_name: str,
        stock_data: Dict[str, Any],
        technical_analysis: Dict[str, Any],
        fundamental_data: Dict[str, Any]
    ) -> ClaudeResponse:
        """
        Verify a rumor using web search and analysis.
        
        Args:
            rumor: The rumor to verify
            ticker: Stock ticker
            company_name: Company name
            stock_data: Current stock data
            technical_analysis: Technical indicators
            fundamental_data: Fundamental metrics
            
        Returns:
            ClaudeResponse with verification result
        """
        context = {
            "task": "verify_rumor",
            "rumor": rumor,
            "ticker": ticker,
            "company_name": company_name,
            "stock_data": stock_data,
            "technical_analysis": technical_analysis,
            "fundamental_data": fundamental_data,
        }
        
        prompt = f"""
RUMOR TO VERIFY:
"{rumor}"

STOCK: {ticker} ({company_name})

I have gathered the following data for you:

CURRENT STOCK DATA:
{json.dumps(stock_data, indent=2, default=str)}

TECHNICAL ANALYSIS:
{json.dumps(technical_analysis, indent=2, default=str)}

FUNDAMENTAL DATA:
{json.dumps(fundamental_data, indent=2, default=str)}

YOUR TASK:
1. Search the web to verify this rumor
2. Check official sources (NSE, BSE, SEBI, company website)
3. Check credible news sources (Economic Times, Moneycontrol, Livemint)
4. Analyze if the claim is mathematically possible
5. Look for any scam indicators

PROVIDE YOUR RESPONSE IN THIS FORMAT:
1. VERDICT: TRUE / FALSE / PARTIALLY TRUE / UNVERIFIED / SCAM
2. PLAUSIBILITY SCORE: 0-100%
3. SUPPORTING EVIDENCE: (list what supports the rumor)
4. CONTRADICTING EVIDENCE: (list what contradicts the rumor)
5. SOURCES CHECKED: (list URLs and what you found)
6. MATHEMATICAL ANALYSIS: (if applicable, show the math)
7. SCAM INDICATORS: (if any red flags)
8. RECOMMENDATION: (what should the user do)
9. WHAT TO WATCH: (upcoming events/announcements to monitor)

Respond in english only.
Be direct and helpful. Protect the user from bad decisions.
"""
        
        return self.chat(prompt, enable_web_search=True)
    
    def analyze_stock(
        self,
        ticker: str,
        company_name: str,
        stock_data: Dict[str, Any],
        technical_analysis: Dict[str, Any],
        fundamental_data: Dict[str, Any],
        user_question: Optional[str] = None
    ) -> ClaudeResponse:
        """
        Provide comprehensive stock analysis.
        
        Args:
            ticker: Stock ticker
            company_name: Company name
            stock_data: Current stock data
            technical_analysis: Technical indicators
            fundamental_data: Fundamental metrics
            user_question: Specific question from user
            
        Returns:
            ClaudeResponse with analysis
        """
        question_part = ""
        if user_question:
            question_part = f"\nUSER'S SPECIFIC QUESTION: {user_question}\n"
        
        prompt = f"""
ANALYZE THIS STOCK:
{ticker} ({company_name})
{question_part}

CURRENT DATA:
{json.dumps(stock_data, indent=2, default=str)}

TECHNICAL ANALYSIS:
{json.dumps(technical_analysis, indent=2, default=str)}

FUNDAMENTAL DATA:
{json.dumps(fundamental_data, indent=2, default=str)}

YOUR TASK:
1. If needed, search for recent news about this stock
2. Synthesize all the data into a clear analysis
3. Explain in simple language (like talking to a friend)
4. Give a clear recommendation

PROVIDE:
1. QUICK SUMMARY: 2-3 lines on what kind of stock this is
2. TECHNICAL VIEW: What the charts say (explain RSI, MACD simply)
3. FUNDAMENTAL VIEW: Is it expensive or cheap? Good business?
4. NEWS/SENTIMENT: Any recent news affecting it?
5. RECOMMENDATION: BUY / HOLD / SELL with reasoning
6. TARGET PRICE: If buying, what's a good target?
7. STOP LOSS: Where to cut losses?
8. RISK LEVEL: LOW / MEDIUM / HIGH / VERY HIGH
9. BEST FOR: What kind of investor is this stock good for?

Use simple Hindi/English. Explain terms simply.
Example: "RSI 75 hai matlab stock overbought hai - bahut log kharid chuke, thoda wait karo"
"""
        
        return self.chat(prompt, enable_web_search=True)
    
    def predict_impact(
        self,
        ticker: str,
        company_name: str,
        event: str,
        current_price: float,
        stock_data: Dict[str, Any],
        historical_events: Optional[List[Dict]] = None
    ) -> ClaudeResponse:
        """
        Predict the impact of an event on stock price.
        
        Args:
            ticker: Stock ticker
            company_name: Company name
            event: The hypothetical event
            current_price: Current stock price
            stock_data: Current stock data
            historical_events: Past similar events if available
            
        Returns:
            ClaudeResponse with prediction
        """
        history_part = ""
        if historical_events:
            history_part = f"\nHISTORICAL SIMILAR EVENTS:\n{json.dumps(historical_events, indent=2)}\n"
        
        prompt = f"""
PREDICT IMPACT:

STOCK: {ticker} ({company_name})
CURRENT PRICE: ₹{current_price:,.2f}

EVENT TO ANALYZE:
"{event}"
{history_part}

STOCK DATA:
{json.dumps(stock_data, indent=2, default=str)}

YOUR TASK:
1. Search the web for similar past events (for this company and others)
2. Analyze how markets typically react to such events
3. Consider the company's size and sector
4. Provide probability-weighted scenarios

PROVIDE:
1. EVENT TYPE: (Acquisition / Split / Dividend / Management Change / etc.)

2. SCENARIOS:
   - SMALL IMPACT: X% to Y% move, new price ₹A to ₹B
   - MEDIUM IMPACT: X% to Y% move, new price ₹A to ₹B  
   - LARGE IMPACT: X% to Y% move, new price ₹A to ₹B

3. MOST LIKELY SCENARIO: Which one and why

4. TIMELINE: 
   - Immediate (day 1)
   - Short term (1 week)
   - Medium term (1 month)

5. HISTORICAL REFERENCE:
   - Similar past events and their impact

6. COULD GO NEGATIVE?
   - When such events cause stock to FALL instead

7. SIMPLE EXPLANATION:
   - Explain in Hindi/English why this event affects stock price

Example format:
"Agar Reliance koi tech company acquire kare worth ₹5000 Cr, 
toh expect karo +4-6% rise in 1-2 days. 
Kyunki historically Reliance ke acquisitions pe market positive 
react karta hai, especially tech mein."
"""
        
        return self.chat(prompt, enable_web_search=True)
    
    def give_investment_advice(
        self,
        capital: float,
        risk_level: str,
        experience_years: float,
        investment_horizon: float,
        monthly_income: Optional[float] = None,
        existing_holdings: Optional[List[str]] = None,
        interested_in_fno: bool = False
    ) -> ClaudeResponse:
        """
        Give personalized investment advice.
        
        Args:
            capital: Available capital in INR
            risk_level: low/medium/high
            experience_years: Years of market experience
            investment_horizon: Investment period in years
            monthly_income: Monthly income (optional)
            existing_holdings: Current holdings (optional)
            interested_in_fno: Whether user asked about F&O
            
        Returns:
            ClaudeResponse with personalized advice
        """
        holdings_part = ""
        if existing_holdings:
            holdings_part = f"\nEXISTING HOLDINGS: {', '.join(existing_holdings)}\n"
        
        income_part = ""
        if monthly_income:
            income_part = f"\nMONTHLY INCOME: ₹{monthly_income:,.0f}\n"
        
        prompt = f"""
GIVE INVESTMENT ADVICE:

USER PROFILE:
- Capital Available: ₹{capital:,.0f}
- Risk Tolerance: {risk_level}
- Experience: {experience_years} years in stock market
- Investment Horizon: {investment_horizon} years
- Interested in F&O: {"Yes" if interested_in_fno else "No"}
{income_part}{holdings_part}

YOUR TASK:
1. Assess if this user should even be in stocks
2. Recommend the right investment STYLE for them
3. Create a specific portfolio allocation
4. Warn about risks appropriate to their level

PROVIDE:

1. STYLE RECOMMENDATION:
   - SIP vs Lumpsum
   - Should they do F&O? (with clear reasoning)
   - Intraday / Swing / Positional / Long-term?

2. F&O SUITABILITY:
   - YES / NO with clear reasons
   - If NO, what they need to do first
   - If YES, how much capital to allocate

3. SUGGESTED PORTFOLIO:
   Create a specific portfolio with:
   - Stock name
   - Amount to invest
   - Percentage of portfolio
   - Why this stock

4. EXPECTED OUTCOMES:
   - Conservative estimate (X% return, ₹Y value)
   - Optimistic estimate (X% return, ₹Y value)
   - Time period for these returns

5. WARNINGS:
   - Specific risks for their profile
   - What NOT to do

6. ACTION PLAN:
   - Step by step what to do
   - When to invest (all at once? monthly?)
   - When to review

Use simple Hindi/English.
Be realistic - don't promise unrealistic returns.
Protect the user from taking too much risk.

Example:
"Tumhare liye F&O nahi hai abhi. Kyun? Capital kam hai (₹1L), 
experience sirf 6 months. F&O mein 1 din mein 50% ja sakta hai.
Pehle 2-3 saal stocks mein invest karo, samjho, phir F&O try karna."
"""
        
        return self.chat(prompt, enable_web_search=True)
    
    def explain_term(
        self,
        term: str,
        language: str = "hinglish",
        detail_level: str = "simple"
    ) -> ClaudeResponse:
        """
        Explain a financial term simply.
        
        Args:
            term: The term to explain
            language: hindi/english/hinglish
            detail_level: simple/detailed/expert
            
        Returns:
            ClaudeResponse with explanation
        """
        prompt = f"""
EXPLAIN THIS TERM: "{term}"

Language: {language}
Detail Level: {detail_level}

YOUR TASK:
Explain this financial term so a common person can understand.

RULES:
1. Use a real-life example (chai dukaan, sabzi mandi, etc.)
2. Show the formula if applicable
3. Explain what HIGH and LOW values mean
4. Give a stock market example

FORMAT:
1. SIMPLE EXPLANATION: (2-3 lines, like explaining to your friend)
2. REAL-LIFE EXAMPLE: (relatable example)
3. FORMULA: (if applicable)
4. IN STOCKS: (how to use this when analyzing stocks)
5. GOOD vs BAD VALUES: (what numbers are good/bad)

Example for "P/E Ratio":
"P/E Ratio matlab Price-to-Earnings ratio.

SIMPLE: Agar chai ki dukaan saal mein ₹1 lakh kamaati hai, 
aur koi usse ₹10 lakh mein khareedna chahe, toh P/E = 10.
Matlab 10 saal ki kamaai ke barabar price.

FORMULA: P/E = Stock Price ÷ Earnings Per Share

STOCKS MEIN: Reliance ka P/E 25 hai matlab log ₹25 de rahe 
hain har ₹1 ki kamaai ke liye.

GOOD vs BAD:
- P/E 10-15 = Sasta (ya growth kam)
- P/E 15-25 = Normal
- P/E 25+ = Mehenga (ya high growth expected)"
"""
        
        return self.chat(prompt, enable_web_search=False)
    
    def understand_intent(
        self,
        message: str
    ) -> ClaudeResponse:
        """
        Understand what the user wants from their message.
        
        Args:
            message: User's message
            
        Returns:
            ClaudeResponse with intent analysis
        """
        prompt = f"""
UNDERSTAND THIS USER MESSAGE:
"{message}"

Analyze and extract:

1. INTENT: What does the user want?
   - verify_rumor (checking if something is true)
   - analyze_stock (want stock analysis)
   - get_advice (want investment advice)
   - predict_impact (what-if scenario)
   - explain_term (want to learn something)
   - compare_stocks (compare multiple stocks)
   - general_question (other)

2. COMPANIES MENTIONED:
   - List any company names or tickers mentioned
   - Include aliases (e.g., "Mukesh Ambani company" = Reliance)

3. CLAIM/RUMOR: (if verify_rumor)
   - What exactly is being claimed?

4. TIMEFRAME:
   - Short term / Long term / Not specified

5. USER SOPHISTICATION:
   - Beginner / Intermediate / Advanced
   - (based on language and terms used)

6. LANGUAGE PREFERENCE:
   - Hindi / English / Hinglish

7. URGENCY:
   - High / Normal / Low

Respond in JSON format:
{{
    "intent": "...",
    "companies": ["..."],
    "claim": "...",
    "timeframe": "...",
    "user_level": "...",
    "language": "...",
    "urgency": "..."
}}
"""
        
        return self.chat(prompt, enable_web_search=False)
    
    # =========================================================================
    # HELPER METHODS
    # =========================================================================
    
    def _build_context_message(
        self, 
        message: str, 
        context: Dict[str, Any]
    ) -> str:
        """Build a message with context."""
        context_str = json.dumps(context, indent=2, default=str)
        return f"""
USER MESSAGE:
{message}

CONTEXT DATA:
{context_str}
"""
    
    def _parse_response(self, response) -> ClaudeResponse:
        """Parse Claude API response."""
        try:
            # Extract text content
            message_parts = []
            web_searches = 0
            sources = []
            
            for block in response.content:
                if hasattr(block, 'text'):
                    message_parts.append(block.text)
                elif hasattr(block, 'type'):
                    if block.type == 'web_search_tool_result':
                        web_searches += 1
                        # Extract sources from web search results
                        if hasattr(block, 'content'):
                            for result in block.content:
                                if hasattr(result, 'url'):
                                    sources.append({
                                        "url": result.url,
                                        "title": getattr(result, 'title', ''),
                                    })
            
            message = "\n".join(message_parts)
            
            return ClaudeResponse(
                success=True,
                message=message,
                web_searches_used=web_searches,
                sources=sources,
                raw_response=response.model_dump() if hasattr(response, 'model_dump') else None
            )
            
        except Exception as e:
            logger.error(f"Error parsing Claude response: {e}")
            return ClaudeResponse(
                success=False,
                message="Error parsing AI response.",
                web_searches_used=0,
                sources=[],
                error=str(e)
            )


# =============================================================================
# CONVENIENCE FUNCTIONS
# =============================================================================

def get_claude() -> ClaudeAI:
    """Get a Claude AI instance."""
    return ClaudeAI()


def quick_chat(message: str, web_search: bool = True) -> str:
    """Quick chat with Claude."""
    claude = ClaudeAI()
    response = claude.chat(message, enable_web_search=web_search)
    return response.message if response.success else f"Error: {response.error}"
