"""Certificate search for the n = 4 theorem (floating-point SDP proposes weights; n4lib.check certifies each leaf rigorously).
Octree on the cube [0, 3/4]^3 in (z_1, z_2, z_3).  Leaf strategies in order: inherited weights, SDP at the centre over the entries that are
non-singular on the box, the same with ray 4 anchored in the three triples that contain it; otherwise split.
argv: tau_num tau_den procs [maxdepth].  Writes n4_cert.json and assembles verify_n4.py (n4lib.py + embedded certificate)."""
import sys, json, zlib, base64, math
import numpy as np, cvxpy as cp
from multiprocessing import Pool
from n4lib import *
K = 1 << 16; R0 = 0.75
def sdp(z, allowed):
    q = [cp.Variable(len(ENTRIES), nonneg=True) for _ in range(4)]; t = cp.Variable(); cons = [cp.sum(v) == 1 for v in q]; A = [0]*4
    for ti, (T, l) in enumerate(TRIPLES):
        for ei, e in enumerate(ENTRIES):
            if ei not in allowed[ti]: cons.append(q[ti][ei] == 0); continue
            try: d = entry(list(z), T, l, e)
            except ZeroDivisionError: cons.append(q[ti][ei] == 0); continue
            for i, u in d.items():
                co = [j for j in range(4) if j != i]; f = z[l]**2/max(1 - z[i]**2, 1e-300)
                if f < 1e-14: continue
                M = np.eye(3) if u == "I" else np.outer([u[j] for j in co], [u[j] for j in co]); A[i] = A[i] + q[ti][ei]*(f*M)
    for i in range(4):
        ze = np.array([z[j] for j in range(4) if j != i]); Q, _ = np.linalg.qr(np.c_[ze, np.eye(3)]); E = Q[:, 1:]
        if not isinstance(A[i], int): cons.append(t*np.eye(2) - E.T @ A[i] @ E >> 0)
    try: cp.Problem(cp.Minimize(t), cons).solve(solver=cp.CLARABEL)
    except Exception: return None
    if t.value is None: return None
    W = []
    for v in q:
        x = np.maximum(v.value, 0); x[x < 2e-4] = 0; k = np.floor(x/x.sum()*K).astype(int); k[int(np.argmax(k))] += K - k.sum(); W.append([[int(ei), int(kk)] for ei, kk in enumerate(k) if kk > 0])
    return W
def toW(Wk): return [{ei: Iv(k)/Iv(K) for ei, k in ks} for ks in Wk]
ANCH4 = [{ei for ei, e in enumerate(ENTRIES) if T[e[1]] == 3} for T, l in TRIPLES[:3]] + [set(range(len(ENTRIES)))]
def prove(lo, size, tau, depth, maxdepth, inh):
    """inh: weights (ints) inherited from an ancestor, or None."""
    hi = [x + size for x in lo]
    if outside(lo, hi): return "O"
    own = None
    if zbox(lo, hi) is not None:
        if inh is not None and check(lo, hi, tau, toW(inh)): return "I"
        ctr = [x + size/2 for x in lo]; s2 = sum(x*x for x in ctr)
        if s2 < 1:
            z = ctr + [math.sqrt(1 - s2)]; us = usable(lo, hi)
            for allowed in (us, [u & a for u, a in zip(us, ANCH4)]):
                Wk = sdp(z, allowed)
                if Wk is not None and check(lo, hi, tau, toW(Wk)): return ["C", Wk]
                if Wk is not None and own is None: own = Wk
    if depth >= maxdepth: return "FAIL"
    h = size/2; nxt = own if own is not None else inh
    return ["S", own if own is not None else 0] + [prove([lo[0] + a*h, lo[1] + b*h, lo[2] + c*h], h, tau, depth + 1, maxdepth, nxt) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
def job(a): return prove(*a)
def count(node, st):
    if node == "O": st[0] += 1
    elif node == "FAIL": st[3] += 1
    elif node == "I" or node[0] == "C": st[1] += 1
    else:
        st[2] += 1
        for ch in node[2:]: count(ch, st)
    return st
if __name__ == "__main__":
    num, den = int(sys.argv[1]), int(sys.argv[2]); tau = math.nextafter(num/den, 0); md = int(sys.argv[4]) if len(sys.argv) > 4 else 16
    h = R0/4; subs = [([a*h, b*h, c*h], h) for a in range(4) for b in range(4) for c in range(4)]
    with Pool(int(sys.argv[3])) as p: res = p.map(job, [(lo, sz, tau, 2, md, None) for lo, sz in subs], chunksize=1)
    def build(a0, b0, c0, n):       # reassemble the two top levels
        if n == 1: return res[(a0*4 + b0)*4 + c0]
        return ["S", 0] + [build(a0 + a*(n//2), b0 + b*(n//2), c0 + c*(n//2), n//2) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    tree = build(0, 0, 0, 4); st = count(tree, [0, 0, 0, 0]); print("tree: %d outside leaves, %d certified leaves, %d splits, %d FAILED leaves" % tuple(st), flush=True)
    if st[3]: json.dump(tree, open("n4_tree_failed.json", "w")); sys.exit(1)
    cert = dict(R=R0, tau=[num, den], K=K, tree=tree); raw = json.dumps(cert, separators=(",", ":")).encode(); open("n4_cert.json", "wb").write(raw)
    blob = base64.b85encode(zlib.compress(raw, 9)).decode(); lib = open("n4lib.py").read(); head = open("verify_n4_head.txt").read(); tail = open("verify_n4_tail.txt").read()
    open("verify_n4.py", "w").write(head + lib.split('"""', 2)[1].split("MODEL.", 1)[1].join(("MODEL.", '"""')) + lib.split('"""', 2)[2] + tail.replace("@BLOB@", "\\\n".join(blob[i:i+120] for i in range(0, len(blob), 120))))
    print("wrote verify_n4.py (%d bytes of certificate, %d compressed)" % (len(raw), len(blob)))
