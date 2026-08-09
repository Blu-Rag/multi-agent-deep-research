"""Backward-compatible imports for the legacy root-level module."""

from src.multi_agent_deep_research.tools.web_search import (
    SearchResponse,
    SearchResult,
    web_searchs,
)

__all__ = ["SearchResponse", "SearchResult", "web_searchs"]
