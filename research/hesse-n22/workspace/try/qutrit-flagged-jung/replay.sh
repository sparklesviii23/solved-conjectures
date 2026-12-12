#!/bin/sh
set -eu
dir=$(mktemp -d)
${CXX:-c++} -std=c++20 -O3 ${CXXFLAGS:-} verify.cpp -o "$dir/check"
for j in 12 13 14 15; do
    "$dir/check" "$j" > "$dir/$j" &
    echo "$!" > "$dir/$j.pid"
done
for j in 0 1 2 3 4 5 6 7 8 9 10 11; do
    "$dir/check" "$j" > "$dir/$j"
done
for j in 12 13 14 15; do
    wait "$(cat "$dir/$j.pid")"
done
for j in 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15; do
    grep "^PASS $j " "$dir/$j"
done | awk '{n++; sum+=$4; print} END{if(n!=16)exit 1; printf "PASS all 16 charts with %d boxes\n",sum}'
