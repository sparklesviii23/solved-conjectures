#!/bin/sh
set -eu
cd "$(dirname "$0")"
cd code && python3 -I check.py && python3 -I control.py
