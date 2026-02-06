#!/bin/bash
# Helper script to search DOJ Epstein files

if [ -z "$1" ]; then
    echo "Usage: ./search-helper.sh <search_term> [page_number]"
    exit 1
fi

SEARCH_TERM="$1"
PAGE="${2:-1}"

echo "Searching for: $SEARCH_TERM (Page: $PAGE)"
echo "----------------------------------------"

curl -s "https://www.justice.gov/multimedia-search?keys=${SEARCH_TERM}&page=${PAGE}" \
  -H 'accept: */*' \
  -H 'accept-language: en-US,en;q=0.9' \
  -H 'cache-control: no-cache' \
  -H 'user-agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36' \
  -H 'x-queueit-ajaxpageurl: https%3A%2F%2Fwww.justice.gov%2Fepstein'
