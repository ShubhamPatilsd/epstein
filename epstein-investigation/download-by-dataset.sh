#!/bin/bash
# Download Epstein documents organized by dataset

cd "$(dirname "$0")"

# DataSet 9 documents
echo "Downloading DataSet 9..."
for doc in EFTA00313694 EFTA00313681 EFTA00314009 EFTA01197073 EFTA01154475 EFTA00313875 EFTA00316653; do
    echo "  - $doc.pdf"
    curl -s "https://www.justice.gov/epstein/files/DataSet%209/${doc}.pdf" -o "documents/dataset-9/${doc}.pdf"
    sleep 0.5
done

# DataSet 10 documents
echo "Downloading DataSet 10..."
for doc in EFTA01961642; do
    echo "  - $doc.pdf"
    curl -s "https://www.justice.gov/epstein/files/DataSet%2010/${doc}.pdf" -o "documents/dataset-10/${doc}.pdf"
    sleep 0.5
done

# DataSet 11 documents
echo "Downloading DataSet 11..."
for doc in EFTA02713574 EFTA02684444; do
    echo "  - $doc.pdf"
    curl -s "https://www.justice.gov/epstein/files/DataSet%2011/${doc}.pdf" -o "documents/dataset-11/${doc}.pdf"
    sleep 0.5
done

echo "Download complete!"
echo "Summary:"
find documents -name "*.pdf" -type f | wc -l | xargs echo "Total PDFs:"
ls -lh documents/*/
