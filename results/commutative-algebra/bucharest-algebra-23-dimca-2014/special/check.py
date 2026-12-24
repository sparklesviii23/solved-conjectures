# Read Singular output lines (from ana.lib) and evaluate Conjecture 3.14 of Dimca-Popescu (arXiv 1403.5921):
#   st(V) >= (n+1)(d-2) - ct(V)   for V: f=0 in P^n with only isolated singularities.
# Also checks Lemma 3.1 (deg F = T - ct, tau = multiplicity of S/I) as an independent consistency test.
import sys

def smooth_hf(n, d, K):
    base = [1] * (d - 1)            # 1 + t + ... + t^(d-2)
    c = [1]
    for _ in range(n + 1):
        new = [0] * (len(c) + len(base) - 1)
        for i, a in enumerate(c):
            for j, b in enumerate(base):
                new[i + j] += a * b
        c = new
    return [c[k] if k < len(c) else 0 for k in range(K + 1)]

def parse(line):
    parts = [p.strip() for p in line.split('|')]
    name, n, d = parts[0].split()
    if 'skip' in line:
        return name, int(n), int(d), None, None, parts[1]
    hm = [int(x) for x in parts[2].split()[1].split(',')]
    hi = [int(x) for x in parts[3].split()[1].split(',')]
    return name, int(n), int(d), hm, hi, parts[1]

def evaluate(n, d, hm, hi):
    T = (n + 1) * (d - 2)
    K = len(hm) - 1
    sm = smooth_hf(n, d, K)
    tau = hm[-1]
    assert hm[-1] == hm[-2] == hm[-3], 'HF of M(f) not yet stable at T+1'
    ct = -1
    for k in range(K + 1):
        if hm[k] == sm[k]:
            ct = k
        else:
            break
    st = K
    while st > 0 and hm[st - 1] == tau:
        st -= 1
    tauI = hi[-1]
    degF = K
    while degF > 0 and hi[degF - 1] == tauI:
        degF -= 1
    N = [a - b for a, b in zip(hm, hi)]
    return dict(T=T, tau=tau, ct=ct, st=st, bound=T - ct, degF=degF, tauI=tauI,
                lemma_ok=(tauI == tau and degF == T - ct),
                selfdual=all(N[k] == N[T - k] for k in range(T + 1)) and all(x == 0 for x in N[T + 1:]),
                holds=st >= T - ct, eq=st == T - ct, N=N)

if __name__ == '__main__':
    bad = 0
    for line in open(sys.argv[1]):
        if '|' not in line or 'SD' not in line:
            continue
        name, n, d, hm, hi, sd = parse(line)
        if hm is None:
            print(f'{name:28s} n={n} d={d} {sd} (not isolated or smooth: excluded)')
            continue
        r = evaluate(n, d, hm, hi)
        flag = 'OK ' if r['holds'] else 'VIOLATION'
        if not r['holds'] or not r['lemma_ok'] or not r['selfdual']:
            bad += 1
        Ns = ','.join(str(x) for x in r['N'][:r['T'] + 1])
        print(f"{name:28s} n={n} d={d} T={r['T']:2d} tau={r['tau']:4d} ct={r['ct']:2d} st={r['st']:2d} "
              f"T-ct={r['bound']:2d} {flag} eq={int(r['eq'])} lemma={int(r['lemma_ok'])} dual={int(r['selfdual'])} N=[{Ns}]")
    print('flagged', bad)
