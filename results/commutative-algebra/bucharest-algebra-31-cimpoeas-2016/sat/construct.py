# Explicit constructions of result.md (bitmask sets, bit v-1 = vertex v).
#   path_partition(seq, m): Lemma P_m (path theorem): partition of Ind_m(path seq) with tops >= phi(len(seq), m)
#   theorem_c(part, n, m):  Theorem C: partition of D(n,m) (cycle) -> partition of D(n+m+1,m),
#                           new vertices n+1..n+m+1 inserted between n and 1.
# Usage:
#   python3 -I construct.py path m N out                 (writes a path partition of 1..N)
#   python3 -I construct.py step m n in out [times]      (applies Theorem C `times` times, default 1)
import sys

def phi(n, m): return n + 1 - (n + 1) // (m + 1) - (-(-(n + 1) // (m + 1)))
def bits(vs):
    x = 0
    for v in vs: x |= 1 << (v - 1)
    return x

def path_partition(seq, m):
    N = len(seq)
    if N <= m - 1:
        return [(0, bits(seq))]
    if N == m:  # boundary of a simplex: [{s_1..s_{i-1}}, seq \ s_i]
        return [(bits(seq[:i]), bits(seq) & ~bits([seq[i]])) for i in range(N)]
    if N <= 2 * m:  # transversal construction, q = N-m-1; positions 1..N
        q = N - m - 1
        P = lambda lst: bits([seq[i - 1] for i in lst])
        allb = bits(seq); out = []
        C0 = list(range(q + 2, m + 1))
        for y in C0:  # transversals meeting C0, y = least element of Z in C0
            out.append((P([c for c in C0 if c < y]), allb & ~P([y])))
        for x in range(1, q + 2):        # x = max Z in Left = [1, q+1]
            for y in range(1, x + 1):    # y + m = min Z in Right = [m+1, N]
                out.append((P(list(range(x + 1, y + m))), allb & ~P([x, y + m])))
        return out
    # N >= 2m+1: recursion from N0 = N-m-1 >= m (Lemma LP)
    N0 = N - m - 1
    seq0, A = seq[:N0], seq[N0:]
    R = seq0[-(m - 1):] if m > 1 else []
    out = []
    for F, G in path_partition(seq0, m):
        r = 0
        while r < len(R) and G >> (R[len(R) - 1 - r] - 1) & 1: r += 1
        run = R[len(R) - r:] if r else []
        seg = run + A
        runb = bits(run); Fr = F & runb
        for f, g in path_partition(seg, m):
            if Fr & ~g: continue
            out.append((F | f, (G & ~runb) | g))
    return out

def theorem_c(part, n, m):
    assert n >= 2 * m
    A = list(range(n + 1, n + m + 2))      # a_0 .. a_m
    R = list(range(n - m + 2, n + 1))      # last m-1 vertices, R[-1] = n is adjacent to a_0
    L = list(range(1, m))                  # first m-1 vertices, L[0] = 1 is adjacent to a_m
    out = []
    for F, G in part:
        r = 0
        while r < m - 1 and G >> (R[m - 2 - r] - 1) & 1: r += 1
        u = 0
        while u < m - 1 and G >> (L[u] - 1) & 1: u += 1
        assert r + u <= m - 1, "top not a cycle face"
        runs = (R[m - 1 - r:] if r else []) + L[:u]
        seg = (R[m - 1 - r:] if r else []) + A + L[:u]
        runb = bits(runs); Fr = F & runb
        for f, g in path_partition(seg, m):
            if Fr & ~g: continue
            out.append((F | f, (G & ~runb) | g))
    # Q part: path faces S' of 1..n with prefix run u, suffix run r, r+u >= m
    for r in range(1, m):
        for u in range(1, m):
            if r + u < m: continue
            Ru = bits(list(range(1, u + 1)) + list(range(n - r + 1, n + 1)))
            mid = list(range(u + 2, n - r))
            al, be = m - 1 - r, m - 1 - u
            W1 = A[:al + 1]; W2 = A[m - be:]; Mid = A[al + 1:m - be]
            ch = lambda W: [(bits(W[:i]), bits(W) & ~bits([W[i]])) for i in range(len(W))]
            K = [(a0 | b0, a1 | b1 | bits(Mid)) for a0, a1 in ch(W1) for b0, b1 in ch(W2)]
            for U, V in path_partition(mid, m):
                for t0, t1 in K:
                    out.append((Ru | U | t0, Ru | V | t1))
    return out

def glue(part, n, m):
    # Lemma G: partition of Ind_m(path 1..n) -> partition of D(n+m+1, m); new vertices n+1..n+m+1 between n and 1.
    assert n >= 2 * m - 2
    A = list(range(n + 1, n + m + 2)); R = list(range(n - m + 2, n + 1)); L = list(range(1, m))
    ch = lambda W: [(bits(W[:i]), bits(W) & ~bits([W[i]])) for i in range(len(W))]
    out = []
    for F, G in part:
        r = 0
        while r < m - 1 and G >> (R[m - 2 - r] - 1) & 1: r += 1
        u = 0
        while u < m - 1 and G >> (L[u] - 1) & 1: u += 1
        runs = (R[m - 1 - r:] if r else []) + L[:u]; runb = bits(runs)
        if r + u >= m and F & runb == runb:      # K route: bottom contains both runs
            al, be = m - 1 - r, m - 1 - u
            W1 = A[:al + 1]; W2 = A[m - be:]; Mid = A[al + 1:m - be]
            for a0, a1 in ch(W1):
                for b0, b1 in ch(W2):
                    out.append((F | a0 | b0, G | a1 | b1 | bits(Mid)))
            continue
        seg = (R[m - 1 - r:] if r else []) + A + L[:u]   # filter route
        Fr = F & runb
        for f, g in path_partition(seg, m):
            if Fr & ~g: continue
            out.append((F | f, (G & ~runb) | g))
    return out

def glue_tau(part, n, m, taufile, b=None):
    # Lemma G': as glue, but the local part uses the exact link partitions stored by tau.py
    T = {}
    for l in open(taufile):
        w = l.split(); r, u, Fs, v = map(int, w[:4])
        T[r, u, Fs] = [tuple(map(int, x.split(':'))) for x in w[4:]]
    b = b or m + 1
    A = list(range(n + 1, n + b + 1)); R = list(range(n - m + 2, n + 1)); L = list(range(1, m))
    out = []
    for F, G in part:
        r = 0
        while r < m - 1 and G >> (R[m - 2 - r] - 1) & 1: r += 1
        u = 0
        while u < m - 1 and G >> (L[u] - 1) & 1: u += 1
        seg = (R[m - 1 - r:] if r else []) + A + L[:u]
        runs = (R[m - 1 - r:] if r else []) + L[:u]; runb = bits(runs)
        Fs = sum(1 << i for i, v in enumerate(seg) if F >> (v - 1) & 1)
        mp = lambda x: bits([seg[i] for i in range(len(seg)) if x >> i & 1])
        for f, g in T[r, u, Fs]:
            out.append((F | mp(f), (G & ~runb) | (F & runb) | mp(g)))
    return out

def read(fn):
    return [tuple(map(int, l.split())) for l in open(fn) if l.strip() and not l.startswith('#')]

def complete(part, n, m):
    # add singleton intervals [H,H] for the faces of D(n,m) not covered (truncated SAT partitions omit faces above k)
    full = (1 << n) - 1
    rot = lambda x, r: ((x << r) | (x >> (n - r))) & full if r % n else x
    cov = set()
    for F, G in part:
        D = G & ~F; s = D
        while True:
            cov.add(F | s)
            if s == 0: break
            s = (s - 1) & D
    extra = []
    for x in range(full + 1):
        a = x
        for i in range(1, m): a &= rot(x, i)
        if a == 0 and x not in cov: extra.append((x, x))
    return part + extra
def write(fn, part, hdr):
    with open(fn, 'w') as o:
        o.write('# ' + hdr + '\n')
        for F, G in part: o.write(f"{F} {G}\n")

if __name__ == '__main__':
    mode = sys.argv[1]; m = int(sys.argv[2])
    if mode == 'path':
        N = int(sys.argv[3]); p = path_partition(list(range(1, N + 1)), m)
        write(sys.argv[4], p, f"path N={N} m={m} phi={phi(N, m)} min_top={min(bin(G).count('1') for F, G in p)}")
    elif mode == 'glue':
        n = int(sys.argv[3]); part = read(sys.argv[4])
        b = int(sys.argv[7]) if len(sys.argv) > 7 else m + 1
        part = glue_tau(part, n, m, sys.argv[6], b) if len(sys.argv) > 6 else glue(part, n, m); n += b
        write(sys.argv[5], part, f"cycle n={n} m={m} phi={phi(n, m)} min_top={min(bin(G).count('1') for F, G in part)}")
        print(n, m, 'intervals', len(part), 'min_top', min(bin(G).count('1') for F, G in part), 'phi', phi(n, m))
    elif mode == 'step':
        n = int(sys.argv[3]); part = complete(read(sys.argv[4]), int(sys.argv[3]), m); times = int(sys.argv[6]) if len(sys.argv) > 6 else 1
        for _ in range(times):
            part = theorem_c(part, n, m); n += m + 1
        write(sys.argv[5], part, f"cycle n={n} m={m} phi={phi(n, m)} min_top={min(bin(G).count('1') for F, G in part)}")
        print(n, m, 'intervals', len(part), 'min_top', min(bin(G).count('1') for F, G in part), 'phi', phi(n, m))
