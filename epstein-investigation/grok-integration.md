# Grok Integration Guide

## Quick Upload (JavaScript Method)

### Direct File Upload via JavaScript
```javascript
// Find file input
const fileInput = document.querySelector('input[type="file"]');

// Create file list
const files = [...]; // array of File objects
fileInput.files = files; // Note: This doesn't work directly

// Alternative: Trigger file picker programmatically
fileInput.click();

// Or: Create FormData and upload
const formData = new FormData();
formData.append('files', file);
```

### Upload Workflow
1. **Find file input**: `document.querySelector('input[type="file"]')`
2. **Click to open dialog**: `fileInput.click()`
3. **Select files**: User selects from system file picker
4. **Type instructions**: "Analyze these documents for: [list of analysis goals]"
5. **Send message**: Press Enter

## Grok DOM Elements

- Input field: `input[placeholder="Ask anything"]` or `[contenteditable]`
- File button: `input[type="file"]`
- Send button: Usually auto-triggered on Enter key
- Response area: Main content div (auto-scrolls)

## Analysis Instructions for Grok

When uploading Epstein PDFs, include:
```
Analyze these 10 DOJ Epstein files. Extract and organize:

1. PEOPLE: Names, titles, relationships
2. LOCATIONS: All places mentioned (island, properties, cities)
3. DATES/TIMELINE: Events with dates
4. TRAVEL: Flight logs, movements between locations
5. ORGANIZATIONS: Companies, entities, trusts
6. KEY CONNECTIONS: Links between entities

Format as structured JSON or tables for easy reference.
```
