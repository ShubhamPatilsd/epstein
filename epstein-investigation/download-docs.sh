#!/bin/bash
# Download Epstein documents in batches

BASE_URL="https://www.justice.gov/epstein/files"

# Array of documents to download (from search results)
declare -a DOCS=(
    "DataSet%209/EFTA00313694.pdf"
    "DataSet%209/EFTA00313681.pdf"
    "DataSet%209/EFTA00314009.pdf"
    "DataSet%209/EFTA01197073.pdf"
    "DataSet%2011/EFTA02713574.pdf"
    "DataSet%2011/EFTA02684444.pdf"
    "DataSet%209/EFTA01154475.pdf"
    "DataSet%209/EFTA00313875.pdf"
    "DataSet%209/EFTA00316653.pdf"
    "DataSet%2010/EFTA01961642.pdf"
)

echo "Downloading ${#DOCS[@]} documents..."

for doc in "${DOCS[@]}"; do
    filename=$(basename "$doc")
    dataset=$(echo "$doc" | grep -o "DataSet[^/]*" | sed 's/%20/-/g')

    echo "Downloading $filename from $dataset..."
    wget -q --show-progress -P "./documents/$dataset/" "$BASE_URL/$doc" 2>&1

    # Be nice to the server
    sleep 1
done

echo "Download complete!"
