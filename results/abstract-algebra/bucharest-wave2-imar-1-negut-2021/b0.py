"""dim B_0|n for the shuffle algebra of a quiver (Negut, arXiv 2109.14517, Def 2.2, Def 3.3, Def 3.6).

B_0|n = { F in S_{n,0} : F has slope <= 0 }, where
  * F is a Laurent polynomial in z_{i,a} (i in I, 1<=a<=n_i), symmetric in each colour,
    homogeneous of total degree 0 (vdeg F = 0 * hdeg F = 0);
  * slope <= 0 (3.6) with m = 0: for all 0<=k<=n, F(xi z_{i1..ik_i}, rest)/xi^{<k,n-k>} has a
    finite limit xi -> oo, <k,l> = sum_{i,j} k_i l_j #(arrows i->j).  By symmetry this says: every
    monomial has, for every choice of k_i variables of each colour i, exponent sum <= <k,n-k>;
    i.e. sum_i (sum of the k_i largest exponents of colour i) <= <k,n-k>;
  * wheel conditions (2.4) (read from the PDF; the text layer drops the factor q/t_e): for every arrow e = i->j,
      F|_{z_{ia} = q z_{jb}/t_e = q z_{ic}} = 0  and  F|_{z_{ja} = t_e z_{ib} = q z_{jc}} = 0
    (a != c, and a,b,c distinct if i = j).
q, t_e are generic; we specialise them to random residues mod a prime P.  Since rank can only drop
under specialisation, the computed dimension is a rigorous UPPER bound for dim over Q(q,t_e), and
equals it with high probability (we use two independent specialisations).

Basis: orbit sums m_lam = prod_i m_{lam_i}(z_{i,*}).  Slope condition is a condition on lam.
Wheel restriction: with z_{a1} = q w, z_{a2} = w, z_{b1} = c w (c = t_e or q/t_e), one has
  m_lam|_{...} = sum_{(alpha,beta,gamma)} q^alpha c^gamma w^{alpha+beta+gamma} m_{lam - {alpha,beta,gamma}}(rest)
over sequences of values drawable from the multisets (alpha, beta from lam_i, gamma from lam_j).
"""
import itertools, random, sys, json
import numpy as np
from collections import Counter

P = 2147483647


def pairing(k, l, arrows):
    return sum(k[i] * l[j] for (i, j) in arrows)


def sorted_tuples(m, lo, hi):
    # non-increasing tuples of length m with entries in [lo, hi]
    if m == 0:
        yield ()
        return
    def rec(prefix, maxv, left):
        if left == 0:
            yield tuple(prefix)
            return
        for v in range(maxv, lo - 1, -1):
            prefix.append(v)
            yield from rec(prefix, v, left - 1)
            prefix.pop()
    yield from rec([], hi, m)


def basis(n, arrows):
    I = len(n)
    hi = []
    lo = []
    for i in range(I):
        ei = [1 if x == i else 0 for x in range(I)]
        nm = [n[x] - ei[x] for x in range(I)]
        hi.append(pairing(ei, nm, arrows))
        lo.append(-pairing(nm, ei, arrows))
    ks = [k for k in itertools.product(*[range(x + 1) for x in n])]
    bound = {k: pairing(k, [n[x] - k[x] for x in range(I)], arrows) for k in ks}
    # per-colour candidate lists with prefix sums; prune colour-wise using k = k_i e_i
    per = []
    for i in range(I):
        L = []
        for lam in sorted_tuples(n[i], lo[i], hi[i]):
            pre = [0]
            for v in lam:
                pre.append(pre[-1] + v)
            ok = True
            for ki in range(n[i] + 1):
                k = tuple(ki if x == i else 0 for x in range(I))
                if pre[ki] > bound[k]:
                    ok = False
                    break
            if ok:
                L.append((lam, pre))
        per.append(L)
    out = []
    def rec(i, chosen, tot):
        if i == I:
            if tot != 0:
                return
            for k in ks:
                if sum(chosen[x][1][k[x]] for x in range(I)) > bound[k]:
                    return
            out.append(tuple(c[0] for c in chosen))
            return
        for c in per[i]:
            chosen.append(c)
            rec(i + 1, chosen, tot + c[1][-1])
            chosen.pop()
    rec(0, [], 0)
    return out


def draws(lam, r):
    """ordered sequences of r values drawn from multiset lam (tuple), with the remainder (sorted desc)."""
    c = Counter(lam)
    res = []
    def rec(seq):
        if len(seq) == r:
            rest = []
            for v in sorted(c, reverse=True):
                rest += [v] * c[v]
            res.append((tuple(seq), tuple(rest)))
            return
        for v in list(c):
            if c[v] > 0:
                c[v] -= 1
                seq.append(v)
                rec(seq)
                seq.pop()
                c[v] += 1
    rec([])
    return res


def constraints(n, arrows, B, q, ts):
    """rows: dict (form_id, s, mu) -> {col: coeff mod P}"""
    I = len(n)
    rows = {}
    qinv = pow(q, P - 2, P)
    forms = []
    # (2.4) as printed in the PDF: F|_{z_ia = q z_jb / t_e = q z_ic} = 0 and F|_{z_ja = t_e z_ib = q z_jc} = 0.
    # form (a, b, mult): two variables of colour a set to q w and w, one variable of colour b set to mult*w.
    #   first condition : a = i, b = j, z_jb = t_e w         (mult = t_e)
    #   second condition: a = j, b = i, z_ib = (q/t_e) w     (mult = q/t_e)
    # for a loop (i = j) both are imposed, with a, b, c distinct.
    for e, (i, j) in enumerate(arrows):
        te = ts[e]
        qt = q * pow(te, P - 2, P) % P
        for (a, b, mult) in ((i, j, te), (j, i, qt)):
            if a == b:
                if n[a] >= 3:
                    forms.append((a, b, mult))
            elif n[a] >= 2 and n[b] >= 1:
                forms.append((a, b, mult))
    for fid, (a, b, mult) in enumerate(forms):
        for col, lam in enumerate(B):
            if a == b:
                for (al, ga, be), rest in draws(lam[a], 3):
                    mu = list(lam)
                    mu[a] = rest
                    key = (fid, al + ga + be, tuple(mu))
                    coef = pow(q, al % (P - 1), P) * pow(mult, ga % (P - 1), P) % P
                    d = rows.setdefault(key, {})
                    d[col] = (d.get(col, 0) + coef) % P
            else:
                for (al, be), resta in draws(lam[a], 2):
                    for (ga,), restb in draws(lam[b], 1):
                        mu = list(lam)
                        mu[a] = resta
                        mu[b] = restb
                        key = (fid, al + be + ga, tuple(mu))
                        coef = pow(q, al % (P - 1), P) * pow(mult, ga % (P - 1), P) % P
                        d = rows.setdefault(key, {})
                        d[col] = (d.get(col, 0) + coef) % P
    return rows


def rank_mod_p(rows, N):
    """rank of sparse rows (list of dicts) mod P, dense numpy elimination in chunks."""
    if not rows or N == 0:
        return 0
    piv = {}      # pivot col -> dense row (normalised, pivot=1)
    piv_rows = np.zeros((0, N), dtype=np.int64)
    piv_cols = []
    CH = 2000
    rows = list(rows)
    for s in range(0, len(rows), CH):
        chunk = rows[s:s + CH]
        M = np.zeros((len(chunk), N), dtype=np.int64)
        for r, d in enumerate(chunk):
            for c, v in d.items():
                M[r, c] = v
        # reduce by existing pivots
        for idx, c in enumerate(piv_cols):
            f = M[:, c].copy()
            nz = np.nonzero(f)[0]
            if len(nz):
                M[nz] = (M[nz] - (f[nz, None] * piv_rows[idx][None, :]) % P) % P
        # eliminate within chunk
        new_rows = []
        new_cols = []
        for r in range(M.shape[0]):
            row = M[r]
            nzc = np.nonzero(row)[0]
            if len(nzc) == 0:
                continue
            c = nzc[0]
            inv = pow(int(row[c]), P - 2, P)
            row = (row * inv) % P
            M[r] = row
            # eliminate column c in later rows of the chunk
            f = M[r + 1:, c].copy()
            nz = np.nonzero(f)[0]
            if len(nz):
                M[r + 1 + nz] = (M[r + 1 + nz] - (f[nz, None] * row[None, :]) % P) % P
            # also eliminate column c from earlier pivot rows (keep reduced)
            new_rows.append(row.copy())
            new_cols.append(c)
        if new_rows:
            NR = np.array(new_rows, dtype=np.int64)
            # reduce older pivot rows by new ones is not needed for rank; only need: future rows reduced
            # by all pivots in order. Since new rows were reduced by old pivots, sequential reduction works
            # provided old pivot rows have zeros in new pivot columns? Not guaranteed; reduce future rows
            # by old pivots first, then new ones (order preserved below).
            piv_rows = np.vstack([piv_rows, NR]) if piv_rows.size else NR
            piv_cols += new_cols
    return len(piv_cols)


def dim_B0(n, arrows, seed=1):
    B = basis(n, arrows)
    rnd = random.Random(seed)
    q = rnd.randrange(2, P - 1)
    ts = [rnd.randrange(2, P - 1) for _ in arrows]
    rows = constraints(n, arrows, B, q, ts)
    rk = rank_mod_p(rows.values(), len(B))
    return len(B) - rk, len(B), len(rows)


def rank_fast(rows, N, p):
    """rank mod a prime p < 2^19 of sparse rows, keeping a reduced row echelon basis and reducing
    each chunk of rows by one float64 matrix product (exact: entries < 2^19, at most 2^15 terms)."""
    assert p < 2 ** 19 and N < 2 ** 15
    rows = list(rows)
    if not rows or N == 0:
        return 0
    R = np.zeros((0, N))          # RREF rows (pivot entries 1, zero in other pivot columns)
    pc = []                       # pivot columns
    CH = 400
    for s in range(0, len(rows), CH):
        chunk = rows[s:s + CH]
        M = np.zeros((len(chunk), N))
        for r, d in enumerate(chunk):
            for c, v in d.items():
                M[r, c] = v % p
        if pc:
            M = np.mod(M - np.mod(M[:, pc] @ R, p), p)
        newr, newc = [], []
        for r in range(M.shape[0]):
            row = M[r]
            nz = np.nonzero(row)[0]
            if len(nz) == 0:
                continue
            c = int(nz[0])
            inv = pow(int(row[c]), p - 2, p)
            row = np.mod(row * inv, p)
            M[r] = row
            f = M[r + 1:, c].copy()
            idx = np.nonzero(f)[0]
            if len(idx):
                M[r + 1 + idx] = np.mod(M[r + 1 + idx] - np.mod(np.outer(f[idx], row), p), p)
            # keep earlier new rows reduced in column c
            for k in range(len(newr)):
                fk = newr[k][c]
                if fk:
                    newr[k] = np.mod(newr[k] - np.mod(fk * row, p), p)
            newr.append(row.copy())
            newc.append(c)
        if newr:
            NR = np.array(newr)
            if pc:
                R = np.mod(R - np.mod(R[:, newc] @ NR, p), p)
                R = np.vstack([R, NR])
            else:
                R = NR
            pc += newc
    return len(pc)


def dim_B0_fast(n, arrows, seed=1, p=524287):
    global P
    B = basis(n, arrows)
    rnd = random.Random(seed)
    oldP = P
    P = p
    try:
        q = rnd.randrange(2, p - 1)
        ts = [rnd.randrange(2, p - 1) for _ in arrows]
        rows = constraints(n, arrows, B, q, ts)
    finally:
        P = oldP
    rk = rank_fast(rows.values(), len(B), p)
    return len(B) - rk, len(B), len(rows)


if __name__ == "__main__":
    arrows = json.loads(sys.argv[1])
    n = tuple(json.loads(sys.argv[2]))
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    print(n, dim_B0(n, [tuple(a) for a in arrows], seed))
