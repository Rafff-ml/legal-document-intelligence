from src.json_extracter import extract_legal_informationn

sample_text = """
W.P. No. 123/2025
Date: 10 December 2025

Ramesh Kumar
Petitioner

State of Karnataka
Respondent

Under Section 420 of the Indian Penal Code.
Article 21 of the Constitution of India.
"""

result = extract_legal_informationn(sample_text)

print(result)
        