from langchain.tools import tool
from dotenv import load_dotenv
import os
from tavily import TavilyClient
from pydantic import BaseModel, HttpUrl, AnyUrl

load_dotenv()


class SearchResult(BaseModel):
    title: str
    url: HttpUrl | AnyUrl
    content: str
    score: float | None = None
    published_date: str | None = None


class SearchResponse(BaseModel):
    query: str
    results: list[SearchResult]


class TavilySearchTool:
    def __init__(self):
        self.client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

    def search(self, query: str, max_results: int = 3, search_depth: str = "basic"):
        raw = self.client.search(
            query=query, max_results=max_results, search_depth=search_depth
        )
        result = SearchResponse(
            query=raw["query"],
            results=[SearchResult.model_validate(item) for item in raw["results"]],
        )
        return result.model_dump_json()


search_tool = TavilySearchTool()


@tool
def web_searchs(query: str) -> SearchResult:
    """Search the web for recent news and updates from reliable sources on topic"""
    return search_tool.search(query)
