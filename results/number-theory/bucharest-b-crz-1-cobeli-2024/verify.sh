#!/bin/sh
set -eu
cd "$(dirname "$0")"
cd code && clang -O3 -o diamh diamh.c && ./diamh 30
