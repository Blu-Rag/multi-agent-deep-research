from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model

from .tools.scrape_page import scrape_pages
from .tools.web_search import web_searchs

load_dotenv()

llm = init_chat_model(
    model="mistral-medium-latest",
    model_provider="mistralai",
    max_tokens=512,
    temperature=0.5,
)


def build_web_search_agent():
    return create_agent(
        model="mistral-medium-latest",
        tools=[web_searchs],
    )


def build_scrape_page_agent():
    return create_agent(model="mistral-medium-latest", tools=[scrape_pages])


__all__ = ["llm", "build_web_search_agent", "build_scrape_page_agent"]
