#!/bin/sh
set -eu
cd "$(dirname "$0")"
cd code && gap -q sl64.g && python3 -I member.py
