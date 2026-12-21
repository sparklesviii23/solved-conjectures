#!/bin/sh
# (c) 2026 Vlad-Andrei Pomirleanu
set -eu
cd "$(dirname "$0")/.."
exec python3 -E -S -B verify_published.py
