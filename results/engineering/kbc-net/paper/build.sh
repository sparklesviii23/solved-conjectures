#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
python3 ../scripts/verify_tex_numbers.py
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
tectonic --keep-logs --outdir "$tmp" main.tex
pdftotext "$tmp/main.pdf" "$tmp/text"
if grep -E '\?\?|\[\?\]' "$tmp/text" || grep -E 'Overfull|Missing character|undefined references|undefined citations' "$tmp/main.log"; then
  exit 1
fi
mv "$tmp/main.pdf" KBC-Net.pdf
