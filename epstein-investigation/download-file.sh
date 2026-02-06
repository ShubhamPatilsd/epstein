#!/usr/bin/env bash

set -e

URL=""
OUT=""

usage() {
  echo "Usage: $0 -u <url> -o <output_file>"
  exit 1
}

while getopts ":u:o:" opt; do
  case ${opt} in
    u) URL="$OPTARG" ;;
    o) OUT="$OPTARG" ;;
    *) usage ;;
  esac
done

if [ -z "$URL" ] || [ -z "$OUT" ]; then
  usage
fi

curl -s \
  -H "User-Agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)" \
  -b "ak_bmsc=<COOKIE_VALUE>; justiceGovAgeVerified=true; QueueITAccepted-SDFrts345E-V3_usdojsearch=<COOKIE_VALUE>" \
  "$URL" \
  -o "$OUT"
