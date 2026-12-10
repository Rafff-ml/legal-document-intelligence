import re 
import spacy

nlp = spacy.load("en_core_web_sm")

def extract_names(text):

    doc = nlp(text)

    names = []

    for entity in doc.ents:
        if entity.label_ in ["PERSON", "ORG"]:
            names.append(entity.text)

    return list(set(names))

def extract_dates(text):

    date_patterns = (
        r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b'
        r'|\b\d{1,2}\s+'
        r'(?:January|February|March|April|May|June|July|August|'
        r'September|October|November|December)'
        r'\s+\d{4}\b'
    )    

    dates = re.findall(
        date_patterns,
        text,
        re.IGNORECASE
    )

    return list(dict.fromkeys(dates))

def extract_case_numbers(text):

    case_pattern = (
        r'\b(?:W\.?P\.?|W\.?A\.?|C\.?R\.?P\.?|'
        r'Criminal Appeal|Civil Appeal|'
        r'SLP|O\.?S\.?|C\.?C\.?)'
        r'\s*(?:No\.?|Number)?\s*'
        r'[\w./()-]+'
    )

    case_numbers = re.findall(
        case_pattern,
        text,
        re.IGNORECASE
    )

    return list(dict.fromkeys(case_numbers))

def extract_legal_sections(text):

    section_pattern = (
        r'\b(?:Section|Sections|Sec\.?|Article|Articles)'
        r'\s+\d+[A-Za-z]?(?:\s*\([^)]+\))?'
    )

    sections = re.findall(
        section_pattern,
        text,
        re.IGNORECASE
    )

    return list(dict.fromkeys(sections))



def extract_parties(text):

    lines = [
        line.strip()
        for line in text.splitlines()
        if line.strip()
    ]

    parties = {
        "petitioner": [],
        "respondent": [],
        "plaintiff": [],
        "defendant": []
    }

    roles = {
        "petitioner": "petitioner",
        "respondent": "respondent",
        "plaintiff": "plaintiff",
        "defendant": "defendant"
    }

    for i, line in enumerate(lines):

        for role, keyword in roles.items():

            # Format: Petitioner: Ramesh Kumar
            match = re.match(
                rf'^{keyword}\s*[:\-]\s*(.+)$',
                line,
                re.IGNORECASE
            )

            if match:
                parties[role].append(match.group(1).strip())

            # Format:
            # Ramesh Kumar
            # Petitioner
            elif line.lower() == keyword and i > 0:
                parties[role].append(lines[i - 1])

    return {
        role: list(dict.fromkeys(names))
        for role, names in parties.items()
    }



def extract_legal_information(text):

    return {
        "names": extract_names(text),
        "dates": extract_dates(text),
        "case_numbers": extract_case_numbers(text),
        "legal_sections": extract_legal_sections(text),
        "parties": extract_parties(text)
    }