# Compare hd_chain output with the B-BC-1 exact data (n <= 3019) and check claims (1), (2).
# Usage: python -I compare_chain.py HIGH.jsonl LOW.jsonl
import json, sys
ref = {}
for f in ('../B-BC-1/hd2000.jsonl', '../B-BC-1/hd4000.jsonl'):
    for l in open(f):
        r = json.loads(l); ref[r['n']] = r
hi = {r['n']: r for r in map(json.loads, open(sys.argv[1]))}
lo = {r['n']: r for r in map(json.loads, open(sys.argv[2]))}
mism = 0; cmp = 0
for n in sorted(set(hi) & set(lo)):
    if n in ref:
        for key in ('hI', 'hJ', 'fnI', 'fnJ'):
            cmp += 1
            if hi[n][key] != ref[n][key]: mism += 1; print('mismatch', n, key, hi[n][key], ref[n][key])
        for key in ('hSI', 'hSJ', 'fnSI', 'fnSJ'):
            cmp += 1
            if lo[n][key] != ref[n][key]: mism += 1; print('mismatch', n, key, lo[n][key], ref[n][key])
ns = sorted(set(hi) & set(lo))
bad2 = [n for n in ns if hi[n]['hI'] - hi[n]['hJ'] not in (0, 1)]
bad1 = [n for n in ns if lo[n]['hSI'] - lo[n]['hSJ'] not in (0, 1)]
print('n range', ns[0], ns[-1], 'compared fields', cmp, 'mismatches', mism)
print('claim (2) violations:', bad2[:20], 'claim (1) violations:', bad1[:20])
