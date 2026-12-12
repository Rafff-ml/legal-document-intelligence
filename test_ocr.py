from pathlib import Path
from src.ocr_extractor import extract_text_using_ocr

# Three different legal documents
pdf_files = [
    r"C:\Users\LENOVO\legal-document-intelligence\data\samples\sample_legal_robustness_test.pdf"
]

output_dir = Path("output")
output_dir.mkdir(parents=True, exist_ok=True)

for pdf_path in pdf_files:

    pdf_path = Path(pdf_path)

    print("\n" + "=" * 60)
    print(f"PROCESSING: {pdf_path.name}")
    print("=" * 60)

    try:
        extracted_pages = extract_text_using_ocr(pdf_path)

        output_file = output_dir / f"{pdf_path.stem}_ocr.txt"

        with open(output_file, "w", encoding="utf-8") as file:

            for page in extracted_pages:
                file.write(f"\n--- PAGE {page['page_number']} ---\n")
                file.write(page["text"])
                file.write("\n")

        print(f"Pages processed: {len(extracted_pages)}")
        print(f"Output saved: {output_file}")

    except Exception as error:
        print(f"Error processing {pdf_path.name}: {error}")

