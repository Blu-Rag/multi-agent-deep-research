"""Backward-compatible imports for the legacy root-level module."""

from src.multi_agent_deep_research.prompttemplates import (
    critic_prompt,
    web_search_prompt,
    writer_prompt,
)

__all__ = ["critic_prompt", "web_search_prompt", "writer_prompt"]
