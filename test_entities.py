from src.entity_extractor import extract_legal_information

sample_text = """
IN THE HIGH COURT OF KARNATAKA

W.P. No. 123/2025

Date: 10 December 2025

Between:

Ramesh Kumar
Petitioner

And:

State of Karnataka
Respondent

Under Section 420 of the Indian Penal Code.
Article 21 of the Constitution of India.
"""

result = extract_legal_information(sample_text)

for category, values in result.items():
    print(f"\n{category.upper()}")

    if isinstance(values, dict):
        for role, names in values.items():
            print(f"{role}: {names}")
    else:
        print(values)

        