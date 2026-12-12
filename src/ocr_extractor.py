
from pathlib import Path
import fitz
import pytesseract
from PIL import Image
from pytesseract import Output


def extract_text_using_ocr(pdf_path):

    pdf_path = Path(pdf_path)

    # 1. Validate file
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Provided file is not a PDF.")

    extracted_pages = []

    try:
        # 2. Open PDF safely
        with fitz.open(pdf_path) as document:

            if document.is_encrypted:
                raise ValueError(
                    "PDF is password-protected. Cannot process it."
                )

            if len(document) == 0:
                raise ValueError("PDF contains no pages.")

            # 3. Process pages individually
            for page_number, page in enumerate(document, start=1):

                print(f"Processing page {page_number}...")

                try:
                    # Render page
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

                    # 4. Check whether page is blank
                    grayscale = image.convert("L")

                    extrema = grayscale.getextrema()

                    # A nearly uniform image is likely blank
                    is_blank = (
                        extrema[1] - extrema[0] < 10
                    )

                    if is_blank:
                        extracted_pages.append({
                            "page_number": page_number,
                            "text": "",
                            "status": "blank",
                            "confidence": None
                        })

                        print(f"Page {page_number}: Blank page skipped.")
                        continue

                    # 5. OCR extraction
                    ocr_data = pytesseract.image_to_data(
                        image,
                        lang="eng",
                        config="--oem 3 --psm 3",
                        output_type=Output.DICT
                    )

                    words = []
                    confidences = []

                    for i, word in enumerate(ocr_data["text"]):

                        word = word.strip()

                        try:
                            confidence = float(
                                ocr_data["conf"][i]
                            )
                        except (ValueError, TypeError):
                            confidence = -1

                        if word and confidence >= 0:
                            words.append(word)
                            confidences.append(confidence)

                    text = " ".join(words)

                    average_confidence = (
                        sum(confidences) / len(confidences)
                        if confidences else 0
                    )

                    # 6. Determine page quality status
                    if not text.strip():
                        status = "no_text_detected"
                    elif average_confidence < 50:
                        status = "low_confidence"
                    else:
                        status = "success"

                    extracted_pages.append({
                        "page_number": page_number,
                        "text": text,
                        "status": status,
                        "confidence": round(
                            average_confidence, 2
                        )
                    })

                    print(
                        f"Page {page_number}: {status} "
                        f"(confidence: {average_confidence:.2f})"
                    )

                except Exception as page_error:

                    # Continue processing the remaining pages
                    extracted_pages.append({
                        "page_number": page_number,
                        "text": "",
                        "status": "page_error",
                        "confidence": None,
                        "error": str(page_error)
                    })

                    print(
                        f"Page {page_number} failed: {page_error}"
                    )

    except fitz.FileDataError as error:
        raise ValueError(
            f"Invalid or corrupted PDF: {error}"
        ) from error

    except fitz.FileNotFoundError as error:
        raise FileNotFoundError(
            f"Unable to open PDF: {pdf_path}"
        ) from error

    return extracted_pages
        
