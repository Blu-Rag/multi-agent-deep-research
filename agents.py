"""Backward-compatible imports for the legacy root-level module."""

from src.multi_agent_deep_research.agents import (
    build_scrape_page_agent,
    build_web_search_agent,
    llm,
)

__all__ = ["llm", "build_web_search_agent", "build_scrape_page_agent"]
