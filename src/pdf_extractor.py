from pathlib import Path
import fitz #pymupdf

def extracted_text_from_pdf(pdf_path):
    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"The file {pdf_path} does not exist.")

    if pdf_path.suffix.lower() != '.pdf':
        raise ValueError(f"The file {pdf_path} is not a PDF.")

    extracted_pages = []
    with fitz.open(pdf_path) as document:
        for page_number, page in enumerate(document, start=1):
            text = page.get_text("text")
            extracted_pages.append({
                "page_number": page_number,
                "text": text
            })

    return extracted_pages