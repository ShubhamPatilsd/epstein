#!/bin/bash
# Download Epstein PDFs using working curl command with proper headers

mkdir -p documents/{dataset-9,dataset-10,dataset-11}

# DataSet 9 - 7 documents
echo "Downloading DataSet 9..."
for doc in EFTA00313694 EFTA00313681 EFTA00314009 EFTA01197073 EFTA01154475 EFTA00313875 EFTA00316653; do
    echo "  Downloading $doc.pdf..."
    curl -s -H "User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)" \
        -b "ak_bmsc=<COOKIE_VALUE>; justiceGovAgeVerified=true; QueueITAccepted-SDFrts345E-V3_usdojsearch=<COOKIE_VALUE>" \
        "https://www.justice.gov/epstein/files/DataSet%209/${doc}.pdf" \
        -o "documents/dataset-9/${doc}.pdf"
    sleep 1
done

# DataSet 10 - 1 document
echo "Downloading DataSet 10..."
curl -s -H "User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)" \
    -b "ak_bmsc=<COOKIE_VALUE>; justiceGovAgeVerified=true; QueueITAccepted-SDFrts345E-V3_usdojsearch=<COOKIE_VALUE>" \
    "https://www.justice.gov/epstein/files/DataSet%2010/EFTA01961642.pdf" \
    -o "documents/dataset-10/EFTA01961642.pdf"
sleep 1

# DataSet 11 - 2 documents
echo "Downloading DataSet 11..."
for doc in EFTA02713574 EFTA02684444; do
    echo "  Downloading $doc.pdf..."
    curl -s -H "User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)" \
        -b "ak_bmsc=<COOKIE_VALUE>; justiceGovAgeVerified=true; QueueITAccepted-SDFrts345E-V3_usdojsearch=<COOKIE_VALUE>" \
        "https://www.justice.gov/epstein/files/DataSet%2011/${doc}.pdf" \
        -o "documents/dataset-11/${doc}.pdf"
    sleep 1
done

echo "Download complete!"
echo ""
echo "Downloaded files:"
find documents -name "*.pdf" -type f -exec ls -lh {} \;
