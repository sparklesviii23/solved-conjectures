#!/bin/sh
set -eu
dest=$(mktemp -d)
${CXX:-c++} -O3 -std=c++20 ${CXXFLAGS:-} equal.cpp -o "$dest/verify"
"$dest/verify"
python3 -IS balanced.py
python3 -IS audit_equal.py
