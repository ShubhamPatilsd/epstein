import pdfplumber

pdf_path = "documents/EFTA01731254_TECS_FINAL_CROSSINGS.pdf"

with pdfplumber.open(pdf_path) as pdf:
    print(f"Total pages: {len(pdf.pages)}\n")
    for i, page in enumerate(pdf.pages, 1):
        text = page.extract_text()
        print(f"{'='*80}")
        print(f"PAGE {i}")
        print('='*80)
        print(text)
        print()

