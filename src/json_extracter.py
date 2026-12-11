
import json
from pathlib import Path
from src.entity_extractor import extract_case_numbers, extract_dates, extract_legal_sections, extract_names, extract_names, extract_parties


def extract_legal_informationn(text, output_path="output/legal_information.json"):

    extracted_data = {
        "names": extract_names(text),
        "dates": extract_dates(text),
        "case_numbers": extract_case_numbers(text),
        "parties": extract_parties(text),
        "legal_sections": extract_legal_sections(text)
    }

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(
            extracted_data,
            file,
            indent=4,
            ensure_ascii=False
        )

    return extracted_data
