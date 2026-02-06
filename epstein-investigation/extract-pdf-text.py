#!/usr/bin/env python3
"""
Extract text from Epstein PDFs for analysis
Handles both searchable PDFs and image-based PDFs (with OCR fallback)
"""

import os
import json
import sys
from pathlib import Path

try:
    import PyPDF2
    PYPDF2_AVAILABLE = True
except ImportError:
    PYPDF2_AVAILABLE = False

try:
    from pdf2image import convert_from_path
    from pytesseract import image_to_string
    OCR_AVAILABLE = True
except ImportError:
    OCR_AVAILABLE = False


def extract_text_pypdf(pdf_path):
    """Extract text using PyPDF2"""
    if not PYPDF2_AVAILABLE:
        return None

    try:
        text = ""
        with open(pdf_path, 'rb') as f:
            pdf_reader = PyPDF2.PdfReader(f)
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
        return text if text.strip() else None
    except Exception as e:
        print(f"PyPDF2 error: {e}")
        return None


def extract_text_ocr(pdf_path):
    """Extract text using OCR (Tesseract)"""
    if not OCR_AVAILABLE:
        return None

    try:
        images = convert_from_path(pdf_path)
        text = ""
        for image in images:
            text += image_to_string(image) + "\n"
        return text if text.strip() else None
    except Exception as e:
        print(f"OCR error: {e}")
        return None


def extract_from_pdf(pdf_path):
    """Try to extract text, falling back to OCR if needed"""
    # Try PyPDF2 first (faster)
    text = extract_text_pypdf(pdf_path)
    if text:
        return text, "PyPDF2"

    # Fall back to OCR
    text = extract_text_ocr(pdf_path)
    if text:
        return text, "OCR"

    return None, None


def main():
    docs_dir = Path("documents")
    output_dir = Path("extracted-text")
    output_dir.mkdir(exist_ok=True)

    results = {}

    # Iterate through all datasets
    for dataset_dir in sorted(docs_dir.glob("dataset-*")):
        dataset_name = dataset_dir.name
        results[dataset_name] = {}

        # Process each PDF
        for pdf_file in sorted(dataset_dir.glob("*.pdf")):
            print(f"Extracting: {pdf_file.name}...", end=" ")

            text, method = extract_from_pdf(str(pdf_file))

            if text:
                # Save extracted text
                output_file = output_dir / f"{pdf_file.stem}.txt"
                with open(output_file, 'w') as f:
                    f.write(text)

                results[dataset_name][pdf_file.name] = {
                    "status": "extracted",
                    "method": method,
                    "size": len(text),
                    "output": str(output_file)
                }
                print(f"✓ ({method}, {len(text)} chars)")
            else:
                results[dataset_name][pdf_file.name] = {
                    "status": "failed",
                    "reason": "Could not extract text"
                }
                print("✗ Failed")

    # Save results
    with open("extraction-results.json", 'w') as f:
        json.dump(results, f, indent=2)

    print("\nExtraction complete! Check extraction-results.json")


if __name__ == "__main__":
    main()
