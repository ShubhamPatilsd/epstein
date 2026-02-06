# Token-Efficient Extraction Strategy

## Problem: PDFs are handwritten/image-based
- get_page_text doesn't work on PDF viewer
- Screenshots waste tokens
- Need alternative approach

## Solution: Process Search Results + Download PDFs Locally

### Efficient Workflow

1. **Use Search Results as Index**
   - DOJ search provides text previews
   - Extract document IDs and preview text from search pages
   - Use DOM tools on search results page (not PDF viewer)

2. **Download PDFs for Deep Analysis**
   - Use wget/curl to download PDFs locally
   - Process with Python: pdfplumber, pytesseract (OCR)
   - Extract structured data offline

3. **Build Document Database**
   - Store document metadata in knowledge-graph.json
   - Link documents to entities (people, locations, dates)
   - Only deep-dive when search results indicate importance

### Commands to Set Up

```bash
# Download a PDF
wget -P ./documents/ <PDF_URL>

# Install PDF tools
pip install pdfplumber pytesseract pillow

# OCR extraction script
python extract-pdf.py <pdf_file>
```

### Token Conservation Rules
- NEVER screenshot PDFs repeatedly
- Extract search result data via DOM
- Download and process PDFs locally
- Only view PDF in browser for verification
