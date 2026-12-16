#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I code/huffman_proof_check.py
