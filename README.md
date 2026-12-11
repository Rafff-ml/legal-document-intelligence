# Legal Document Intelligence

A Python-based application for extracting text and key information from legal PDF documents using PDF parsing and OCR.

## Features

- Extract text from digital PDFs using PyMuPDF.
- Extract text from scanned PDFs using Tesseract OCR.
- Identify names and organizations using spaCy.
- Extract dates, case numbers and legal sections using regular expressions.
- Identify parties such as petitioners, respondents, plaintiffs and defendants.
- Save extracted information in structured JSON format.

## Tech Stack

- Python
- PyMuPDF
- Tesseract OCR
- Pytesseract
- Pillow
- spaCy

## Project Structure

```text
legal-document-intelligence/
├── data/
│   ├── input/
│   └── samples/
├── output/
├── src/
│   ├── __init__.py
│   ├── pdf_extractor.py
│   ├── ocr_extractor.py
│   └── entity_extractor.py
├── tests/
├── main.py
├── test_ocr.py
├── test_entities.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone https://github.com/Rafff-ml/legal-document-intelligence.git
cd legal-document-intelligence
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

Install the spaCy English model:

```bash
python -m spacy download en_core_web_sm
```

### 4. Install Tesseract OCR

Install Tesseract separately on your system.

Windows installer: https://github.com/UB-Mannheim/tesseract/wiki

Make sure Tesseract is added to your system PATH.

Verify installation:

```bash
tesseract --version
```

## Usage

Place your PDF documents inside `data/samples/` or `data/input/`.

Run the PDF extraction test:

```bash
python test_ocr.py
```

Run the legal information extraction test:

```bash
python test_entities.py
```

The extracted legal information is automatically saved to:

```text
output/legal_information.json
```

## Sample JSON Output

For a sample legal document, the extracted information follows this structure:

```json
{
    "names": [
        "Ramesh Kumar",
        "State of Karnataka"
    ],
    "dates": [
        "10 December 2025"
    ],
    "case_numbers": [
        "W.P. No. 123/2025"
    ],
    "parties": {
        "petitioner": [
            "Ramesh Kumar"
        ],
        "respondent": [
            "State of Karnataka"
        ],
        "plaintiff": [],
        "defendant": []
    },
    "legal_sections": [
        "Section 420",
        "Article 21"
    ]
}
```

*Note: This is an illustrative output based on sample test text.*

## Current Status

Implemented basic PDF text extraction, OCR for scanned documents, legal information extraction and structured JSON generation.

Further testing and improvements to extraction accuracy are ongoing.