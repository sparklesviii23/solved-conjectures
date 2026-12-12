"""Write a copy of a certificate with exactly one deliberate change. Usage: corrupt.py src dst test."""
import gzip, json, sys
src, dst, test = sys.argv[1:4]
d = json.load(gzip.open(src))
if test == 'delta10':            # multiply the target coefficient delta = z[-1] by 10
    old = d['z'][-1]; d['z'][-1] = 10*old; what = f"z[289]: {old} -> {d['z'][-1]}"
elif test == 'vis77':            # same coefficients, claimed visibility 77/100
    old = d['v']; d['v'] = '77/100'; what = f"v: {old} -> 77/100"
elif test == 'midpivot':         # last diagonal entry of triple block 2390 set to -1
    b = d['triples'][2390]; n = len(b[5]); idx = n*(n+1)//2 - 1
    old = b[6][idx]; b[6][idx] = -1; what = f"triples[2390] lower[{idx}] (diagonal {n-1},{n-1}): {old} -> -1"
elif test == 'offdiag':          # off-diagonal entry (1,0) of quartet block 100 set to 10**30
    b = d['quartets'][100]; old = b[3][1]; b[3][1] = 10**30; what = f"quartets[100] lower[1] (entry 1,0): {old} -> 10**30"
elif test == 'loopedge':         # replace the first edge of transfer 400 by the loop code 5 = 4*1+1
    t = d['transfer'][400]; old = list(t[3]); t[3] = [5] + t[3][1:] if t[3] else [5]; what = f"transfer[400] edges: {old} -> {t[3]}"
elif test == 'z0':               # add 10**12 to the first target coefficient
    old = d['z'][0]; d['z'][0] = old + 10**12; what = f"z[0]: {old} -> {d['z'][0]}"
elif test == 'kernel':           # kernel block 7, entry (1,1) -> 0 (destroys positive definiteness)
    b = d['kernels'][7]; old = b[3][2]; b[3][2] = 0; what = f"kernels[7] lower[2] (diagonal 1,1): {old} -> 0"
elif test == 'kdelta10':         # original encoding: multiply z[-1] by 10
    old = d['z'][-1]; d['z'][-1] = 10*old; what = f"(k-format) z[289]: {old} -> {d['z'][-1]}"
elif test == 'kkernel':          # original encoding: first kernel coefficient (first diagonal) negated
    old = d['kernel'][0]; d['kernel'][0] = -old; what = f"(k-format) kernel[0]: {old} -> {-old}"
elif test == 'affinetag':        # affine: a pair-tagged generator made to use slot 2
    for b in d['kernels']:
        hit = [r for r in b[2] if r[0]]
        if hit:
            r = hit[0]; old = json.dumps(r); r[1][0] = [2]; r[1][1] = []; what = f"affine kernel generator {old} -> {json.dumps(r)}"; break
else:
    raise SystemExit('unknown test')
with open(dst, 'wb') as f:
    f.write(gzip.compress(json.dumps(d, separators=(',', ':')).encode(), mtime=0))
print('corruption:', what)
