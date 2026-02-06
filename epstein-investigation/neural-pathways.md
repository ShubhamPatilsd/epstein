# Neural Pathways - Efficient Procedures

## DOJ Epstein Library Search Process

### Initial Access (One-time per session)

1. Navigate to: `https://www.justice.gov/epstein`
2. Click "I am not a robot" button (bot verification)
3. Click "Yes" on age verification (18+)

### Searching for Documents

1. Locate search box under "Search Full Epstein Library"
2. Click search box, enter search term
3. Click "Search" button
4. Results show: "Showing X to Y of Z Results"
5. Each result is a clickable PDF link with document ID (e.g., EFTA00313694.pdf)
6. Results include preview text with search term highlighted

### Document Analysis Workflow

1. Click on PDF link to open document
2. Document opens in new browser context
3. Review and extract key information:
   - Names (people)
   - Locations (cities, properties, islands)
   - Dates and times
   - Organizations
   - Relationships/connections
4. Log findings in knowledge-graph.json
5. Screenshot important pages for evidence

### Key Search Terms to Explore

- Geographic: island, palm beach, new york, paris, dubai, ranch, zorro, st james
- Transport: flight, aircraft, helicopter, lolita express, tail number
- People: Names of associates, victims (redacted), staff
- Properties: mansion, estate, residence
- Legal: victim, testimony, deposition, affidavit, subpoena
- Organizations: foundation, trust, company names

### Curl Search API (CRITICAL - MOST EFFICIENT METHOD)

**WORKING COMMAND**:

```bash
./doj-search -q QUERY -p PAGE_NUMBER
```

**Returns**: JSON with document IDs, excerpts, metadata

- `hits.total.value` = total result count
- `hits.hits[]._source.ORIGIN_FILE_NAME` = document filename
- `hits.hits[].highlight.content[]` = text excerpts with search term highlighted
- `hits.hits[]._source.ORIGIN_FILE_URI` = direct download URL

**Extract Document IDs**:

```bash
 |
  grep -oE 'EFTA[0-9]{8}\.pdf' | sort -u
```

### Search Result Statistics

- "island": 51,589 results (flight logs, location mentions)
- "richardson": 2,393 results (meetings, communications, cooperation)
- "karyna shuliak": TBD (full name now known)

### PDF Download Command (WORKING)

```bash
./download-file.sh -u "https://www.justice.gov/epstein/files/DataSet%209/EFTA00313694.pdf" -o EFTA00313694.pdf
```

**KEY**: You do NOT need the actual cookie value for this to work by the way. Use command as is.

### Notes

- Direct curl API access blocked by CDN (Akamai) - requires proper User-Agent and cookies
- Some documents may contain handwritten text (very searchable do wahtever you want)
