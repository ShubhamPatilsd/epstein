#!/usr/bin/env bash

set -e

QUERY=""
PAGE=1

usage() {
  echo "Usage: $0 -q \"search term\" [-p page]"
  echo ""
  echo "Options:"
  echo "  -q   Search query (required)"
  echo "  -p   Page number (optional, default: 1)"
  exit 1
}

while getopts ":q:p:" opt; do
  case ${opt} in
    q) QUERY="$OPTARG" ;;
    p) PAGE="$OPTARG" ;;
    *) usage ;;
  esac
done

if [ -z "$QUERY" ]; then
  usage
fi

curl "https://www.justice.gov/multimedia-search?keys=${QUERY}&page=${PAGE}" \
  -H 'accept: */*' \
  -H 'accept-language: en-US,en;q=0.9' \
  -H 'priority: u=1, i' \
  -H 'referer: https://www.justice.gov/epstein' \
  -H 'sec-ch-ua: "Not(A:Brand";v="8", "Chromium";v="144", "Google Chrome";v="144"' \
  -H 'sec-ch-ua-mobile: ?0' \
  -H 'sec-ch-ua-platform: "macOS"' \
  -H 'sec-fetch-dest: empty' \
  -H 'sec-fetch-mode: cors' \
  -H 'sec-fetch-site: same-origin' \
  -H 'user-agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36' \
  -H 'x-queueit-ajaxpageurl: https%3A%2F%2Fwww.justice.gov%2Fepstein'
