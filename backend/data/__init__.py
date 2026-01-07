"""
Data Package
============
Static data like company databases.
"""

from .indian_companies import (
    ALL_COMPANIES,
    NIFTY_50,
    POPULAR_STOCKS,
    ALIAS_MAP,
    search_companies,
    get_all_aliases,
)

__all__ = [
    "ALL_COMPANIES",
    "NIFTY_50",
    "POPULAR_STOCKS",
    "ALIAS_MAP",
    "search_companies",
    "get_all_aliases",
]
