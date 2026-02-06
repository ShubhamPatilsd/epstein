import pdfplumber
import json
import sys

def extract_pdf_text(pdf_path):
    """Extract text from PDF using pdfplumber"""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            text = ""
            for page in pdf.pages:
                text += page.extract_text() + "\n"
            return text
    except Exception as e:
        return f"ERROR: {str(e)}"

files = [
    "documents/dasha-investigation/EFTA02287444_JUNE2-3_2019.pdf",
    "documents/dasha-investigation/EFTA02230013_2K_EUROS.pdf",
    "documents/dasha-investigation/EFTA02287712_WELCOME_LETTER_2G.pdf",
    "documents/dasha-investigation/EFTA02230702_LONDON_TRIP.pdf",
    "documents/dasha-investigation/EFTA01004295_WIRE_TRANSFER.pdf"
]

for pdf_file in files:
    print(f"\n{'='*80}")
    print(f"FILE: {pdf_file}")
    print('='*80)
    text = extract_pdf_text(pdf_file)
    print(text)
    print()

