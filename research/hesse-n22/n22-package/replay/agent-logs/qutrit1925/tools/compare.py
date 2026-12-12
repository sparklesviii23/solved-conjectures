"""Compare two certificate files as parsed JSON, key by key."""
import gzip, json, sys, hashlib
a = json.load(gzip.open(sys.argv[1])); b = json.load(gzip.open(sys.argv[2]))
print('keys', sorted(a) == sorted(b), sorted(a))
same = True
for k in sorted(a):
    eq = a[k] == b.get(k)
    same &= eq
    print(k, 'equal' if eq else 'DIFFERENT', len(a[k]) if isinstance(a[k], list) else a[k])
print('decompressed sha256', hashlib.sha256(gzip.open(sys.argv[1]).read()).hexdigest()[:16], hashlib.sha256(gzip.open(sys.argv[2]).read()).hexdigest()[:16])
print('IDENTICAL CONTENT' if same else 'CONTENT DIFFERS')
assert same
