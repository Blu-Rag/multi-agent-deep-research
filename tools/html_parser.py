from io import BytesIO
from docling.document_converter import DocumentConverter
from docling.datamodel.base_models import DocumentStream
from bs4 import BeautifulSoup

converter = DocumentConverter()


def parse_with_docling(soup: BeautifulSoup) -> str:
    html = str(soup)
    html_bytes = BytesIO(html.encode("utf-8"))

    # Wrap the bytes in a DocumentStream so Docling can infer the format
    # from the filename extension (.html here)
    doc_stream = DocumentStream(name="page.html", stream=html_bytes)

    result = converter.convert(source=doc_stream)
    doc = result.document
    markdown = doc.export_to_markdown()
    return markdown
