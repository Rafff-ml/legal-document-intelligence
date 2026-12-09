from src.ocr_extractor import extract_text_using_ocr

pdf_path = r"data/samples/epa_sample_letter_sent_to_commissioners_dated_february_29_2015.pdf"

pages = extract_text_using_ocr(pdf_path)

with open("output/extractedscanned_text.txt", "w", encoding="utf-8") as file:

    for item in pages:
        page_num = item["page_number"]
        text = item["text"]

        file.write(f"--- Page {page_num} ---\n")
        file.write(f"{text}\n\n")

print("Text successfully extracted and saved!")
#for page in pages:
#    print(f"--- Page {page['page_number']} ---")
#    print(page["text"])

