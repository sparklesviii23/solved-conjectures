#!/bin/sh
set -eu
cd "$(dirname "$0")"
cc -O3 -o eq code/eq.c && ./eq 8
