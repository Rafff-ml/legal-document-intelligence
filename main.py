from src.pdf_extractor import extracted_text_from_pdf

pdf_path = r"C:\Users\LENOVO\legal-document-intelligence\data\samples\B24AD52_THEOERY_OF_COMPUTATION_ASSIGNMENT-2.pdf"

pages = extracted_text_from_pdf(pdf_path)

with open("output/extracted_text.txt", "w", encoding="utf-8") as file:

    for item in pages:
        page_num = item["page_number"]
        text = item["text"]

        file.write(f"--- Page {page_num} ---\n")
        file.write(f"{text}\n\n")

print("Text successfully extracted and saved!")