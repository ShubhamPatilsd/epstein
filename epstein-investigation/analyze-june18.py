import pdfplumber

files = [
    "documents/EFTA01807092_HURRICANE_SHUTTERS.pdf",
    "documents/EFTA01808902_RO_PLANT.pdf",
    "documents/EFTA00076034_USMS_AUSTRIA.pdf"
]

for pdf_file in files:
    print(f"\n{'='*80}")
    print(f"FILE: {pdf_file}")
    print('='*80)
    try:
        with pdfplumber.open(pdf_file) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                print(text)
                print()
    except Exception as e:
        print(f"ERROR: {e}")

