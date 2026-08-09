import requests
from bs4 import BeautifulSoup
from langchain.tools import tool

from .html_parser import parse_with_docling


@tool
def scrape_pages(url: str) -> str | None:
    """Scrape the content of a web page and return it as markdown text."""
    try:
        response = requests.get(
            url,
            timeout=10,
            headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"},
        )
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "lxml")
    except requests.exceptions.RequestException as e:
        print(f"Error fetching the page: {e}")
        return None
    except requests.exceptions.HTTPError as e:
        print(f"HTTP error: {e}")
        return None
    except requests.exceptions.Timeout as e:
        print(f"Request time out: {e}")
        return None
    else:
        soup_cleaned = clean_html(soup)
        markdown = parse_with_docling(soup_cleaned)
        return markdown


def clean_html(soup: BeautifulSoup) -> BeautifulSoup:
    for tag in soup([
        "script",
        "style",
        "noscript",
        "svg",
        "canvas",
        "iframefooter",
        "form",
        "button",
    ]):
        tag.decompose()
    remove_classes = {
        "advert",
        "ads",
        "cookie",
        "sidebar",
        "popup",
        "newsletter",
        "social",
        "share",
        "breadcrumb",
        "comments",
        "related",
        "sponsor",
        "banner",
    }
    elements_to_remove = []
    for elements in soup.find_all(True):
        classes = elements.get("class", [])
        element_ids = elements.get("id", "")
        if any(
            keywords in cls.lower() for cls in classes for keywords in remove_classes
        ):
            elements_to_remove.append(elements)
            continue
        if any(keywords in element_ids.lower() for keywords in remove_classes):
            elements_to_remove.append(elements)
    for element in elements_to_remove:
        if element.parent is not None:
            element.decompose()
    return soup
