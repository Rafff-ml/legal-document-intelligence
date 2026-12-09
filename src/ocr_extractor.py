from pathlib import Path

import fitz
import pytesseract
from PIL import Image

def extract_text_using_ocr(pdf_path):
    pdf_path = Path(pdf_path)
    if not pdf_path.exists():
        raise FileNotFoundError(f"The file {pdf_path} does not exist.")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError(f"The file {pdf_path} is not a PDF.")

    extracted_pages = []

    with fitz.open(pdf_path) as document:

        for page_number, page in enumerate(document, start=1):

            pix = page.get_pixmap(
                dpi=200,
                colorspace=fitz.csRGB,
                alpha=False
            )

            image = Image.frombytes(
                "RGB",
                [pix.width, pix.height], 
                pix.samples
            )

            text = pytesseract.image_to_string(
                image,
                lang="eng"
            )    

            extracted_pages.append({
                "page_number": page_number,
                "text": text
            })

    return extracted_pages        
