#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

if [[ $# -ne 2 ]]; then
  echo 'Usage: replace_header.sh <file> <language>' >&2
  exit 1
fi

file=$1
lang=$2

if [[ ! -f "$file" ]]; then
  printf 'Error: file not found: %s\n' "$file" >&2
  exit 1
fi

case "$lang" in
  bash|python) ;;
  *)
    printf 'Error: unsupported language: %s\n' "$lang" >&2
    exit 1
    ;;
esac

for required in \
  "header.template.top.$lang" \
  "header.template.copyright.$lang" \
  "header.template.bottom.$lang" \
  "extract_header_$lang.awk" \
  "remove_header_$lang.awk"; do
  if [[ ! -f "$SCRIPT_DIR/$required" ]]; then
    printf 'Error: required file not found: %s\n' "$SCRIPT_DIR/$required" >&2
    exit 1
  fi
done

cpyrght_re='copyright([[:blank:]]*((c)|©))?'
year_re='[[:digit:]]{2,}'
date_re="${year_re}(([[:blank:]]*(-|,)[[:blank:]]*|[[:blank:]]+)${year_re})*"
placeholder='Copyright 2022-2026 Barcelona Supercomputing Center (www.bsc.es)'

cpyrghts=()
while IFS= read -r cpyrght; do
  cpyrghts+=("$cpyrght")
done < <(
  awk -f "$SCRIPT_DIR/extract_header_$lang.awk" "$file" |
    grep -Eio "${cpyrght_re}[[:blank:]]+${date_re}[[:blank:]]+.*" || true
)

tmp_file=$(mktemp "${file}.header.XXXXXX")
trap 'rm -f "$tmp_file"' EXIT

cat "$SCRIPT_DIR/header.template.top.$lang" > "$tmp_file"

if [[ ${#cpyrghts[@]} -eq 0 ]]; then
  cat "$SCRIPT_DIR/header.template.copyright.$lang" >> "$tmp_file"
else
  for cpyrght in "${cpyrghts[@]}"; do
    sed "s|$placeholder|$cpyrght|" \
      "$SCRIPT_DIR/header.template.copyright.$lang" >> "$tmp_file"
  done
fi

cat "$SCRIPT_DIR/header.template.bottom.$lang" >> "$tmp_file"
awk -f "$SCRIPT_DIR/remove_header_$lang.awk" "$file" >> "$tmp_file"

chmod --reference="$file" "$tmp_file" 2>/dev/null || true
mv -- "$tmp_file" "$file"
trap - EXIT
