#!/usr/bin/env python3
"""
Direct PDF analysis for Epstein investigation
Extracts text and structures data from PDFs
"""

import json
from pathlib import Path
import sys

# Try different PDF libraries
try:
    import pdfplumber
    PDF_LIB = "pdfplumber"
except ImportError:
    try:
        import PyPDF2
        PDF_LIB = "PyPDF2"
    except ImportError:
        print("Error: No PDF library available. Install pdfplumber or PyPDF2")
        sys.exit(1)

def extract_with_pdfplumber(pdf_path):
    """Extract text using pdfplumber"""
    text_pages = []
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for i, page in enumerate(pdf.pages):
                text_pages.append({
                    "page": i + 1,
                    "text": page.extract_text() or ""
                })
        return text_pages
    except Exception as e:
        print(f"Error with pdfplumber: {e}")
        return None

def extract_with_pypdf2(pdf_path):
    """Extract text using PyPDF2"""
    text_pages = []
    try:
        with open(pdf_path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            for i, page in enumerate(reader.pages):
                text_pages.append({
                    "page": i + 1,
                    "text": page.extract_text() or ""
                })
        return text_pages
    except Exception as e:
        print(f"Error with PyPDF2: {e}")
        return None

def extract_pdf(pdf_path):
    """Extract PDF content using available library"""
    if PDF_LIB == "pdfplumber":
        return extract_with_pdfplumber(pdf_path)
    elif PDF_LIB == "PyPDF2":
        return extract_with_pypdf2(pdf_path)
    return None

def analyze_extracted_text(pages):
    """Analyze extracted text for key information"""
    full_text = "\n".join([p.get("text", "") for p in pages])

    analysis = {
        "total_pages": len(pages),
        "text_length": len(full_text),
        "sample": full_text[:500],  # First 500 chars
        "has_content": len(full_text) > 100
    }

    return analysis

def process_all_pdfs():
    """Process all PDFs in documents folder"""
    docs_dir = Path("documents")
    results = {}

    if not docs_dir.exists():
        print("Error: documents folder not found")
        return

    # Process each dataset
    for dataset_dir in sorted(docs_dir.glob("dataset-*")):
        dataset_name = dataset_dir.name
        results[dataset_name] = {}

        # Process each PDF
        for pdf_file in sorted(dataset_dir.glob("*.pdf")):
            print(f"Analyzing {pdf_file.name}...", end=" ")

            pages = extract_pdf(str(pdf_file))

            if pages:
                analysis = analyze_extracted_text(pages)
                results[dataset_name][pdf_file.name] = {
                    "status": "success",
                    "pages": pages[:3],  # Store first 3 pages
                    "analysis": analysis
                }
                print(f"✓ ({analysis['total_pages']} pages)")
            else:
                results[dataset_name][pdf_file.name] = {
                    "status": "failed",
                    "error": "Could not extract text"
                }
                print("✗")

    # Save results
    output_file = "pdf-analysis-results.json"
    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2)

    print(f"\nAnalysis complete! Results saved to {output_file}")
    print(f"Total PDFs processed: {sum(len(v) for v in results.values())}")

    return results

if __name__ == "__main__":
    print(f"Using PDF library: {PDF_LIB}")
    process_all_pdfs()
