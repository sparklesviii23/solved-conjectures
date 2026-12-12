"""Check whether certificate files share the same structural skeleton (everything except integer coefficients)."""
import gzip, json, sys
def skel(d, affine=False):
    s = {}
    s['triples'] = [(t[0], t[1], t[2], tuple(t[3]), tuple(t[4]), json.dumps(t[5])) for t in d['triples']]
    s['quartets'] = [(t[0], tuple(t[1]), json.dumps(t[2])) for t in d['quartets']]
    s['kernels'] = [(t[0], t[1], json.dumps([g[1] for g in t[2] if not g[0]] if affine else t[2])) for t in d['kernels']]
    s['zeros'] = [json.dumps(t[:4]) for t in d['zeros']]
    s['transfer'] = [json.dumps(t[:5]) for t in d['transfer']]
    return s
files = sys.argv[1:]
ds = [json.load(gzip.open(f)) for f in files]
sk = [skel(d, 'affine' in f) for d, f in zip(ds, files)]
for k in sk[0]:
    print(k, ['same' if s[k] == sk[0][k] else 'DIFFERENT' for s in sk[1:]])
# do the coefficient arrays differ?
for k in ('z',):
    print(k, ['same' if d[k] == ds[0][k] else 'different' for d in ds[1:]])
print('transfer values', ['same' if [t[5] for t in d['transfer']] == [t[5] for t in ds[0]['transfer']] else 'different' for d in ds[1:]])
print('zero values', ['same' if [t[4] for t in d['zeros']] == [t[4] for t in ds[0]['zeros']] else 'different' for d in ds[1:]])
print('triple lowers', ['same' if [t[6] for t in d['triples']] == [t[6] for t in ds[0]['triples']] else 'different' for d in ds[1:]])
z = ds[0]['z']; print('zero entries of z in first file at indices', [i for i, t in enumerate(z) if t == 0])
for d, f in zip(ds, files): print(f.split('/')[-1], 'zero z indices', [i for i, t in enumerate(d['z']) if t == 0])
