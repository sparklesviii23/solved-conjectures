"""Replay the reported input using trial division and direct divisibility."""
import json
from math import isqrt
from pathlib import Path

report = json.loads(Path(__file__).with_name("replay.json").read_text())
n = report["n"]
primes = []
counts = [0] * 4
for p in range(2, n // 2 + 1):
    bound = isqrt(p)
    for d in primes:
        if d > bound:
            break
        if p % d == 0:
            break
    if primes and d <= bound:
        continue
    primes.append(p)
    for j, r in enumerate((3, 5, 7, 11)):
        counts[j] += (n - p) % r == 0
assert len(primes) == report["candidates"] and counts == report["counts"]
assert sum(counts) > len(primes)
print(len(primes), counts, sum(counts))
