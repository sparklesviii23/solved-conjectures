#!/bin/sh
set -eu
cd "$(dirname "$0")"
cd code && python3 -I proof.py && python3 -I validate_bound.py
