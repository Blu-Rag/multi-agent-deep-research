from io import BytesIO

from bs4 import BeautifulSoup
from docling.datamodel.base_models import DocumentStream
from docling.document_converter import DocumentConverter

converter = DocumentConverter()


def parse_with_docling(soup: BeautifulSoup) -> str:
    html = str(soup)
    html_bytes = BytesIO(html.encode("utf-8"))
    doc_stream = DocumentStream(name="page.html", stream=html_bytes)

    result = converter.convert(source=doc_stream)
    doc = result.document
    markdown = doc.export_to_markdown()
    return markdown
