"""
Indian Companies Database
=========================
Comprehensive database of Indian stocks with aliases for natural language matching.
Includes Nifty 50, Nifty Next 50, and other popular stocks.
"""

# =============================================================================
# NIFTY 50 COMPANIES (with aliases)
# =============================================================================

NIFTY_50 = {
    # -------------------------------------------------------------------------
    # BANKING
    # -------------------------------------------------------------------------
    "HDFCBANK": {
        "name": "HDFC Bank Limited",
        "aliases": ["hdfc bank", "hdfc", "hdfcbank"],
        "sector": "Banking",
    },
    "ICICIBANK": {
        "name": "ICICI Bank Limited",
        "aliases": ["icici bank", "icici", "icicibank"],
        "sector": "Banking",
    },
    "SBIN": {
        "name": "State Bank of India",
        "aliases": ["sbi", "state bank", "state bank of india", "sbin"],
        "sector": "Banking",
    },
    "KOTAKBANK": {
        "name": "Kotak Mahindra Bank Limited",
        "aliases": ["kotak", "kotak bank", "kotak mahindra", "kotakbank"],
        "sector": "Banking",
    },
    "AXISBANK": {
        "name": "Axis Bank Limited",
        "aliases": ["axis", "axis bank", "axisbank"],
        "sector": "Banking",
    },
    "INDUSINDBK": {
        "name": "IndusInd Bank Limited",
        "aliases": ["indusind", "indusind bank", "indusindbk"],
        "sector": "Banking",
    },
    
    # -------------------------------------------------------------------------
    # IT / TECHNOLOGY
    # -------------------------------------------------------------------------
    "TCS": {
        "name": "Tata Consultancy Services Limited",
        "aliases": ["tcs", "tata consultancy", "tata consultancy services"],
        "sector": "IT",
    },
    "INFY": {
        "name": "Infosys Limited",
        "aliases": ["infosys", "infy", "infosys ltd"],
        "sector": "IT",
    },
    "WIPRO": {
        "name": "Wipro Limited",
        "aliases": ["wipro", "wipro ltd"],
        "sector": "IT",
    },
    "HCLTECH": {
        "name": "HCL Technologies Limited",
        "aliases": ["hcl", "hcl tech", "hcltech", "hcl technologies"],
        "sector": "IT",
    },
    "TECHM": {
        "name": "Tech Mahindra Limited",
        "aliases": ["tech mahindra", "techm", "tech m"],
        "sector": "IT",
    },
    "LTIM": {
        "name": "LTIMindtree Limited",
        "aliases": ["ltim", "ltimindtree", "lti mindtree", "mindtree"],
        "sector": "IT",
    },
    
    # -------------------------------------------------------------------------
    # ENERGY / OIL & GAS
    # -------------------------------------------------------------------------
    "RELIANCE": {
        "name": "Reliance Industries Limited",
        "aliases": ["reliance", "ril", "reliance industries", "mukesh ambani", "jio"],
        "sector": "Energy",
    },
    "ONGC": {
        "name": "Oil and Natural Gas Corporation Limited",
        "aliases": ["ongc", "oil and natural gas"],
        "sector": "Energy",
    },
    "NTPC": {
        "name": "NTPC Limited",
        "aliases": ["ntpc", "ntpc ltd"],
        "sector": "Power",
    },
    "POWERGRID": {
        "name": "Power Grid Corporation of India Limited",
        "aliases": ["powergrid", "power grid", "pgcil"],
        "sector": "Power",
    },
    "BPCL": {
        "name": "Bharat Petroleum Corporation Limited",
        "aliases": ["bpcl", "bharat petroleum"],
        "sector": "Energy",
    },
    "COALINDIA": {
        "name": "Coal India Limited",
        "aliases": ["coal india", "coalindia", "cil"],
        "sector": "Mining",
    },
    
    # -------------------------------------------------------------------------
    # AUTOMOBILE
    # -------------------------------------------------------------------------
    "MARUTI": {
        "name": "Maruti Suzuki India Limited",
        "aliases": ["maruti", "maruti suzuki", "maruti india"],
        "sector": "Auto",
    },
    "TATAMOTORS": {
        "name": "Tata Motors Limited",
        "aliases": ["tata motors", "tatamotors", "tata motor"],
        "sector": "Auto",
    },
    "M&M": {
        "name": "Mahindra & Mahindra Limited",
        "aliases": ["mahindra", "m&m", "mahindra and mahindra", "mnm"],
        "sector": "Auto",
    },
    "BAJAJ-AUTO": {
        "name": "Bajaj Auto Limited",
        "aliases": ["bajaj auto", "bajaj-auto", "bajajauto"],
        "sector": "Auto",
    },
    "HEROMOTOCO": {
        "name": "Hero MotoCorp Limited",
        "aliases": ["hero", "hero motocorp", "heromotoco", "hero honda"],
        "sector": "Auto",
    },
    "EICHERMOT": {
        "name": "Eicher Motors Limited",
        "aliases": ["eicher", "eicher motors", "eichermot", "royal enfield"],
        "sector": "Auto",
    },
    
    # -------------------------------------------------------------------------
    # FMCG
    # -------------------------------------------------------------------------
    "HINDUNILVR": {
        "name": "Hindustan Unilever Limited",
        "aliases": ["hul", "hindustan unilever", "hindunilvr", "unilever india"],
        "sector": "FMCG",
    },
    "ITC": {
        "name": "ITC Limited",
        "aliases": ["itc", "itc ltd"],
        "sector": "FMCG",
    },
    "NESTLEIND": {
        "name": "Nestle India Limited",
        "aliases": ["nestle", "nestle india", "nestleind"],
        "sector": "FMCG",
    },
    "BRITANNIA": {
        "name": "Britannia Industries Limited",
        "aliases": ["britannia", "britannia industries"],
        "sector": "FMCG",
    },
    "TATACONSUM": {
        "name": "Tata Consumer Products Limited",
        "aliases": ["tata consumer", "tataconsum", "tata tea"],
        "sector": "FMCG",
    },
    
    # -------------------------------------------------------------------------
    # PHARMA / HEALTHCARE
    # -------------------------------------------------------------------------
    "SUNPHARMA": {
        "name": "Sun Pharmaceutical Industries Limited",
        "aliases": ["sun pharma", "sunpharma", "sun pharmaceutical"],
        "sector": "Pharma",
    },
    "DRREDDY": {
        "name": "Dr. Reddy's Laboratories Limited",
        "aliases": ["dr reddy", "drreddy", "dr reddys"],
        "sector": "Pharma",
    },
    "CIPLA": {
        "name": "Cipla Limited",
        "aliases": ["cipla", "cipla ltd"],
        "sector": "Pharma",
    },
    "DIVISLAB": {
        "name": "Divi's Laboratories Limited",
        "aliases": ["divis", "divislab", "divis lab", "divi's"],
        "sector": "Pharma",
    },
    "APOLLOHOSP": {
        "name": "Apollo Hospitals Enterprise Limited",
        "aliases": ["apollo", "apollo hospitals", "apollohosp"],
        "sector": "Healthcare",
    },
    
    # -------------------------------------------------------------------------
    # METALS & MINING
    # -------------------------------------------------------------------------
    "TATASTEEL": {
        "name": "Tata Steel Limited",
        "aliases": ["tata steel", "tatasteel"],
        "sector": "Metal",
    },
    "JSWSTEEL": {
        "name": "JSW Steel Limited",
        "aliases": ["jsw", "jsw steel", "jswsteel"],
        "sector": "Metal",
    },
    "HINDALCO": {
        "name": "Hindalco Industries Limited",
        "aliases": ["hindalco", "hindalco industries"],
        "sector": "Metal",
    },
    "VEDL": {
        "name": "Vedanta Limited",
        "aliases": ["vedanta", "vedl"],
        "sector": "Metal",
    },
    
    # -------------------------------------------------------------------------
    # INFRASTRUCTURE / CEMENT
    # -------------------------------------------------------------------------
    "LT": {
        "name": "Larsen & Toubro Limited",
        "aliases": ["l&t", "lt", "larsen toubro", "larsen & toubro", "lnt"],
        "sector": "Infrastructure",
    },
    "ULTRACEMCO": {
        "name": "UltraTech Cement Limited",
        "aliases": ["ultratech", "ultracemco", "ultratech cement"],
        "sector": "Cement",
    },
    "GRASIM": {
        "name": "Grasim Industries Limited",
        "aliases": ["grasim", "grasim industries"],
        "sector": "Cement",
    },
    "ADANIPORTS": {
        "name": "Adani Ports and Special Economic Zone Limited",
        "aliases": ["adani ports", "adaniports", "apsez"],
        "sector": "Infrastructure",
    },
    
    # -------------------------------------------------------------------------
    # NBFC / FINANCIAL SERVICES
    # -------------------------------------------------------------------------
    "BAJFINANCE": {
        "name": "Bajaj Finance Limited",
        "aliases": ["bajaj finance", "bajfinance", "bajaj fin"],
        "sector": "NBFC",
    },
    "BAJAJFINSV": {
        "name": "Bajaj Finserv Limited",
        "aliases": ["bajaj finserv", "bajajfinsv"],
        "sector": "NBFC",
    },
    "SBILIFE": {
        "name": "SBI Life Insurance Company Limited",
        "aliases": ["sbi life", "sbilife"],
        "sector": "Insurance",
    },
    "HDFCLIFE": {
        "name": "HDFC Life Insurance Company Limited",
        "aliases": ["hdfc life", "hdfclife"],
        "sector": "Insurance",
    },
    
    # -------------------------------------------------------------------------
    # OTHER NIFTY 50
    # -------------------------------------------------------------------------
    "TITAN": {
        "name": "Titan Company Limited",
        "aliases": ["titan", "titan company", "tanishq"],
        "sector": "Consumer Durables",
    },
    "ASIANPAINT": {
        "name": "Asian Paints Limited",
        "aliases": ["asian paints", "asianpaint", "asian paint"],
        "sector": "Consumer Durables",
    },
    "BHARTIARTL": {
        "name": "Bharti Airtel Limited",
        "aliases": ["airtel", "bharti airtel", "bhartiartl", "bharti"],
        "sector": "Telecom",
    },
    "ADANIENT": {
        "name": "Adani Enterprises Limited",
        "aliases": ["adani", "adani enterprises", "adanient", "gautam adani"],
        "sector": "Conglomerate",
    },
    "WIPRO": {
        "name": "Wipro Limited",
        "aliases": ["wipro"],
        "sector": "IT",
    },
}

# =============================================================================
# POPULAR STOCKS (Beyond Nifty 50)
# =============================================================================

POPULAR_STOCKS = {
    # New-age tech
    "ZOMATO": {
        "name": "Zomato Limited",
        "aliases": ["zomato"],
        "sector": "Internet",
    },
    "PAYTM": {
        "name": "One97 Communications Limited",
        "aliases": ["paytm", "one97"],
        "sector": "Fintech",
    },
    "NYKAA": {
        "name": "FSN E-Commerce Ventures Limited",
        "aliases": ["nykaa", "fsn"],
        "sector": "E-commerce",
    },
    "POLICYBZR": {
        "name": "PB Fintech Limited",
        "aliases": ["policybazaar", "policybzr", "pb fintech"],
        "sector": "Fintech",
    },
    "DELHIVERY": {
        "name": "Delhivery Limited",
        "aliases": ["delhivery"],
        "sector": "Logistics",
    },
    
    # PSU Banks
    "BANKBARODA": {
        "name": "Bank of Baroda",
        "aliases": ["bob", "bank of baroda", "bankbaroda", "baroda bank"],
        "sector": "Banking",
    },
    "PNB": {
        "name": "Punjab National Bank",
        "aliases": ["pnb", "punjab national bank"],
        "sector": "Banking",
    },
    "CANBK": {
        "name": "Canara Bank",
        "aliases": ["canara", "canara bank", "canbk"],
        "sector": "Banking",
    },
    "UNIONBANK": {
        "name": "Union Bank of India",
        "aliases": ["union bank", "unionbank"],
        "sector": "Banking",
    },
    
    # Railways / Defense / PSU
    "IRFC": {
        "name": "Indian Railway Finance Corporation Limited",
        "aliases": ["irfc", "railway finance"],
        "sector": "NBFC",
    },
    "IRCTC": {
        "name": "Indian Railway Catering and Tourism Corporation Limited",
        "aliases": ["irctc", "railway catering"],
        "sector": "Tourism",
    },
    "HAL": {
        "name": "Hindustan Aeronautics Limited",
        "aliases": ["hal", "hindustan aeronautics"],
        "sector": "Defense",
    },
    "BEL": {
        "name": "Bharat Electronics Limited",
        "aliases": ["bel", "bharat electronics"],
        "sector": "Defense",
    },
    "BHEL": {
        "name": "Bharat Heavy Electricals Limited",
        "aliases": ["bhel", "bharat heavy electricals"],
        "sector": "Capital Goods",
    },
    
    # Adani Group
    "ADANIPOWER": {
        "name": "Adani Power Limited",
        "aliases": ["adani power", "adanipower"],
        "sector": "Power",
    },
    "ADANIGREEN": {
        "name": "Adani Green Energy Limited",
        "aliases": ["adani green", "adanigreen", "adani renewable"],
        "sector": "Power",
    },
    "ADANITRANS": {
        "name": "Adani Energy Solutions Limited",
        "aliases": ["adani transmission", "adanitrans", "adani energy"],
        "sector": "Power",
    },
    "AWL": {
        "name": "Adani Wilmar Limited",
        "aliases": ["adani wilmar", "awl", "fortune oil"],
        "sector": "FMCG",
    },
    
    # Tata Group
    "TATAPOWER": {
        "name": "Tata Power Company Limited",
        "aliases": ["tata power", "tatapower"],
        "sector": "Power",
    },
    "TATAELXSI": {
        "name": "Tata Elxsi Limited",
        "aliases": ["tata elxsi", "tataelxsi"],
        "sector": "IT",
    },
    "TATACOMM": {
        "name": "Tata Communications Limited",
        "aliases": ["tata comm", "tatacomm", "tata communications"],
        "sector": "Telecom",
    },
    "TATACHEM": {
        "name": "Tata Chemicals Limited",
        "aliases": ["tata chemicals", "tatachem"],
        "sector": "Chemicals",
    },
    
    # Real Estate
    "DLF": {
        "name": "DLF Limited",
        "aliases": ["dlf"],
        "sector": "Real Estate",
    },
    "GODREJPROP": {
        "name": "Godrej Properties Limited",
        "aliases": ["godrej properties", "godrejprop", "godrej prop"],
        "sector": "Real Estate",
    },
    "OBEROIRLTY": {
        "name": "Oberoi Realty Limited",
        "aliases": ["oberoi", "oberoi realty", "oberoirlty"],
        "sector": "Real Estate",
    },
    
    # Others Popular
    "VEDL": {
        "name": "Vedanta Limited",
        "aliases": ["vedanta", "vedl"],
        "sector": "Mining",
    },
    "IDEA": {
        "name": "Vodafone Idea Limited",
        "aliases": ["vodafone idea", "vi", "idea", "vodafone"],
        "sector": "Telecom",
    },
    "YESBANK": {
        "name": "Yes Bank Limited",
        "aliases": ["yes bank", "yesbank"],
        "sector": "Banking",
    },
    "SUZLON": {
        "name": "Suzlon Energy Limited",
        "aliases": ["suzlon", "suzlon energy"],
        "sector": "Power",
    },
    "RPOWER": {
        "name": "Reliance Power Limited",
        "aliases": ["reliance power", "rpower", "rel power"],
        "sector": "Power",
    },
    "RELINFRA": {
        "name": "Reliance Infrastructure Limited",
        "aliases": ["reliance infra", "relinfra", "rel infra"],
        "sector": "Infrastructure",
    },
    "RCOM": {
        "name": "Reliance Communications Limited",
        "aliases": ["reliance communications", "rcom", "rel comm"],
        "sector": "Telecom",
    },
    "LIC": {
        "name": "Life Insurance Corporation of India",
        "aliases": ["lic", "life insurance corporation"],
        "sector": "Insurance",
    },
    "JIOFIN": {
        "name": "Jio Financial Services Limited",
        "aliases": ["jio financial", "jiofin", "jio finance"],
        "sector": "NBFC",
    },
}

# =============================================================================
# COMBINE ALL COMPANIES
# =============================================================================

ALL_COMPANIES = {**NIFTY_50, **POPULAR_STOCKS}

# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def get_all_aliases() -> dict:
    """
    Returns a dictionary mapping all aliases to their ticker symbols.
    Used for fast lookup during natural language processing.
    """
    alias_map = {}
    for ticker, info in ALL_COMPANIES.items():
        # Add the ticker itself as an alias
        alias_map[ticker.lower()] = ticker
        # Add all aliases
        for alias in info.get("aliases", []):
            alias_map[alias.lower()] = ticker
    return alias_map


def search_companies(query: str) -> list:
    """
    Search companies by name or alias.
    Returns list of matching tickers with their info.
    """
    query = query.lower().strip()
    results = []
    
    for ticker, info in ALL_COMPANIES.items():
        # Check ticker
        if query in ticker.lower():
            results.append({"ticker": ticker, "info": info, "match_type": "ticker"})
            continue
        
        # Check name
        if query in info["name"].lower():
            results.append({"ticker": ticker, "info": info, "match_type": "name"})
            continue
        
        # Check aliases
        for alias in info.get("aliases", []):
            if query in alias.lower():
                results.append({"ticker": ticker, "info": info, "match_type": "alias"})
                break
    
    return results


# Pre-compute alias map for fast lookup
ALIAS_MAP = get_all_aliases()
