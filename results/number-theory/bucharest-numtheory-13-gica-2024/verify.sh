#!/bin/sh
set -eu
cd "$(dirname "$0")"
cd code && clang -O3 -o gica gica.c && ./gica 100000000 && python3 -I forms.py && python3 -I cover.py 300000
