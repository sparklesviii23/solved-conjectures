# Round 2 checks for GEOMETRY-19 (answer_r2.md).
# Part 1: Vaisman identities on the model (h_{2n-1} + R, J_st), n = 2, 3, 4:
#   d theta = 0, d omega = theta ^ omega, d theta^c = theta ^ theta^c - omega,
#   omega_T := omega - theta ^ theta^c is >= 0 with kernel span(B, JB).
# Part 2 (Lemma E.4): for g = q + l, q = R^{2m} abelian, l = span(Z, T) central,
#   [x, y] = sigma(x, y) Z, the kernel of inflation H^2(q) -> H^2(g) is R*sigma
#   (0 if sigma = 0), and sigma^m != 0 iff sigma is non-degenerate.
# Exact arithmetic (sympy Rationals). Convention: d alpha(X, Y) = -alpha([X, Y]).
import sympy as sp, itertools, random
import sympy.combinatorics

def wedge_basis(m, k):
    return list(itertools.combinations(range(m), k))

def d_form(form, C, m):
    # form: dict {sorted tuple I: coeff}, a k-form; C[i][j] = list of (l, c) with [e_i, e_j] = sum c e_l
    # (d a)(e_{i0},...,e_{ik}) = sum_{p<q} (-1)^{p+q} a([e_ip, e_iq], e_i0, ..^p..^q.., e_ik)
    out = {}
    k = len(next(iter(form))) if form else 0
    for J in wedge_basis(m, k + 1):
        s = 0
        for p in range(k + 1):
            for q in range(p + 1, k + 1):
                rest = [J[r] for r in range(k + 1) if r not in (p, q)]
                for (l, c) in C.get((J[p], J[q]), []):
                    s += (-1) ** (p + q) * c * eval_form(form, [l] + rest)
        if s != 0:
            out[J] = sp.nsimplify(s)
    return out

def eval_form(form, idx):
    if len(set(idx)) < len(idx):
        return 0
    perm = sorted(range(len(idx)), key=lambda r: idx[r])
    sign = sp.combinatorics.Permutation(perm).signature()
    return sign * form.get(tuple(sorted(idx)), 0)

def wedge(a, b):
    out = {}
    for I, x in a.items():
        for K, y in b.items():
            idx = list(I) + list(K)
            if len(set(idx)) < len(idx):
                continue
            perm = sorted(range(len(idx)), key=lambda r: idx[r])
            sign = sp.combinatorics.Permutation(perm).signature()
            key = tuple(sorted(idx))
            out[key] = out.get(key, 0) + sign * x * y
    return {k: v for k, v in out.items() if v != 0}

def add(a, b, s=1):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + s * v
    return {k: v for k, v in out.items() if v != 0}

ok = True
print("Part 1: Vaisman identities on the model")
for n in (2, 3, 4):
    m = 2 * n
    # basis: 0 = T (= B, Lee field), 1 = Z (= JB), 2k = X_k, 2k+1 = Y_k (k = 1..n-1)
    C = {}
    for k in range(1, n):
        C[(2 * k, 2 * k + 1)] = [(1, 1)]
        C[(2 * k + 1, 2 * k)] = [(1, -1)]
    Jm = sp.zeros(m, m)  # J e_j = sum_i Jm[i, j] e_i
    Jm[1, 0] = 1; Jm[0, 1] = -1
    for k in range(1, n):
        Jm[2 * k + 1, 2 * k] = 1; Jm[2 * k, 2 * k + 1] = -1
    # orthonormal basis; omega(X, Y) = g(JX, Y)
    omega = {}
    for i in range(m):
        for j in range(i + 1, m):
            v = sum(Jm[l, i] * (1 if l == j else 0) for l in range(m))
            if v != 0:
                omega[(i, j)] = v
    theta = {(0,): 1}
    thetac = {}  # theta^c = -theta o J
    for j in range(m):
        v = -sum(theta.get((l,), 0) * Jm[l, j] for l in range(m))
        if v != 0:
            thetac[(j,)] = v
    c1 = d_form(theta, C, m) == {}
    c2 = add(d_form(omega, C, m), wedge(theta, omega), -1) == {}
    c3 = add(d_form(thetac, C, m), add(wedge(theta, thetac), omega, -1), -1) == {}
    omT = add(omega, wedge(theta, thetac), -1)
    # matrix of omega_T(X, J Y) should be the identity on span(e_2..), zero on span(e_0, e_1)
    W = sp.zeros(m, m)
    for (i, j), v in omT.items():
        W[i, j] = v; W[j, i] = -v
    Hm = W * Jm  # H[i, j] = omega_T(e_i, J e_j)
    target = sp.diag(*([0, 0] + [1] * (m - 2)))
    c4 = sp.simplify(Hm - target) == sp.zeros(m, m)
    print(f"  n={n}: d theta=0 {c1}, d omega=theta^omega {c2}, d theta^c = theta^theta^c - omega {c3}, omega_T(X,JY) = diag(0,0,1..1) {c4}")
    ok &= c1 and c2 and c3 and c4

print("Part 2: kernel of inflation H^2(q) -> H^2(g)")
random.seed(7)
for mm in (1, 2, 3):
    q = 2 * mm
    for trial in range(6):
        # sigma: random integer skew matrix, sometimes degenerate, sometimes zero
        S = sp.zeros(q, q)
        if trial > 0:
            for i in range(q):
                for j in range(i + 1, q):
                    S[i, j] = random.randint(-2, 2); S[j, i] = -S[i, j]
            if trial % 3 == 2:   # force a degenerate sigma: kill row/col 0
                for j in range(q):
                    S[0, j] = 0; S[j, 0] = 0
        m = q + 2  # basis: 0..q-1 = q-tilde, q = Z, q+1 = T
        C = {}
        for i in range(q):
            for j in range(q):
                if S[i, j] != 0:
                    C[(i, j)] = [(q, S[i, j])]
        # exact 2-forms of g pulled to q-part: image of d on g* ; inflation kernel = {beta in L2 q* : beta = d gamma}
        imgs = []
        for l in range(m):
            dg = d_form({(l,): 1}, C, m)
            imgs.append([dg.get(I, 0) for I in wedge_basis(q, 2)])  # d gamma lives on q-tilde indices only
        A = sp.Matrix(imgs).T
        kdim = A.rank()
        sig = sp.Matrix([S[i, j] for (i, j) in wedge_basis(q, 2)])
        in_span = (A.row_join(sig)).rank() == kdim
        rank_sigma = S.rank()
        sigma_form = {(i, j): S[i, j] for (i, j) in wedge_basis(q, 2) if S[i, j] != 0}
        pw = {(): 1}
        for _ in range(mm):
            pw = wedge(pw, sigma_form)
        top_nonzero = bool(pw)
        exp_k = 0 if rank_sigma == 0 else 1
        good = (kdim == exp_k) and in_span and (top_nonzero == (rank_sigma == q))
        ok &= good
        print(f"  dim q={q} trial {trial}: rank sigma={rank_sigma}, dim ker infl={kdim}, sigma in ker {in_span}, sigma^{mm}!=0 {top_nonzero} -> {'ok' if good else 'FAIL'}")
print("ALL OK" if ok else "SOME CHECK FAILED")
