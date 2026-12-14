"""Classify invertible monomial solutions of the constant QYBE for dim V = 3.

Braid form: Rcheck(e_x (x) e_y) = lam(x,y) e_{r(x,y)}, r a bijection of X^2 (X = {0,1,2}).
R = P Rcheck solves R12 R13 R23 = R23 R13 R12  <=>  Rcheck solves the braid relation
<=>  r solves the set-theoretic braid relation AND lam solves 27 binomial (monomial) equations.
Equivalence: monomial base change Q = (permutation)(diagonal) and overall scalar.
Output: classes.json with, per S_3-class of r, the Smith invariants of the solution torus and of
the moduli K = ker(gauge)/Lambda (gauge-invariant monomials), plus an exact parametrization.
"""
import itertools, json
from sympy import Matrix, ZZ, gcd
from sympy.matrices.normalforms import smith_normal_form

X = range(3); pairs = [(x, y) for x in X for y in X]; P = {p: i for i, p in enumerate(pairs)}
sols = [tuple(s) for s in json.load(open('settheoretic_bijective_n3.json'))]
def rmap(perm): return {pairs[i]: pairs[perm[i]] for i in range(9)}

def equations(r):
    rows = set()
    for x in X:
        for y in X:
            for z in X:
                v = [0]*9
                a, b = r[(x, y)]; v[P[(x, y)]] += 1
                c, d = r[(b, z)]; v[P[(b, z)]] += 1
                v[P[(a, c)]] += 1
                a2, b2 = r[(y, z)]; v[P[(y, z)]] -= 1
                c2, d2 = r[(x, a2)]; v[P[(x, a2)]] -= 1
                v[P[(d2, b2)]] -= 1
                if any(v): rows.add(tuple(v))
    return Matrix(sorted(rows)) if rows else Matrix.zeros(1, 9)

def gauge_matrix(r):
    """4 x 9: rows d_0,d_1,d_2 (diagonal gauge) and scalar c."""
    M = [[0]*9 for _ in range(4)]
    for (x, y) in pairs:
        u, v = r[(x, y)]; j = P[(x, y)]
        for i in (u, v): M[i][j] += 1
        for i in (x, y): M[i][j] -= 1
        M[3][j] = 1
    return Matrix(M)

def invariants(A):
    """Smith invariants of the cokernel Z^ncols / rowspace(A): (free rank, torsion list)."""
    if A.rows == 0 or A.is_zero_matrix: return A.cols, []
    S = smith_normal_form(A, domain=ZZ)
    diag = [abs(S[i, i]) for i in range(min(S.shape)) if S[i, i] != 0]
    return A.cols - len(diag), [int(d) for d in diag if d != 1]

def kernel_basis(M):
    ns = M.nullspace()
    B = []
    for v in ns:
        den = 1
        for e in v: den = den*e.q // gcd(den, e.q)
        w = v*den; g = 0
        for e in w: g = gcd(g, int(e))
        B.append(w/g)
    # saturate: use Smith form to get a Z-basis of the integer kernel
    K = Matrix.hstack(*B).T if B else Matrix.zeros(0, M.cols)
    return K

def moduli_invariants(E, M):
    """K = (ker_Z M) / Lambda, Lambda = rowspace(E) subset ker M."""
    Kb = integer_kernel(M)            # rows form a Z-basis of ker_Z M
    # express rows of E in basis Kb: solve E = C Kb
    C = Matrix([list(Kb.T.solve_least_squares(Matrix(E.row(i)).T)) for i in range(E.rows)])
    assert C*Kb == E, "Lambda not in ker M"
    assert all(c.is_integer for c in C), "non-integral coordinates"
    return invariants(C), Kb.rows

def integer_kernel(M):
    """Z-basis of {a in Z^n : M a = 0} via Hermite-type elimination (column style)."""
    from sympy.matrices.normalforms import hermite_normal_form
    n = M.cols
    # unimodular U with M U = [H | 0]; last columns of U span the kernel
    A = M.T.row_join(Matrix.eye(n))   # n x (m+n)
    # row-reduce over Z the first m columns using integer row ops
    A = A.as_mutable(); m = M.rows; row = 0
    for col in range(m):
        while True:
            piv = [i for i in range(row, n) if A[i, col] != 0]
            if not piv: break
            i0 = min(piv, key=lambda i: abs(A[i, col]))
            A.row_swap(row, i0)
            done = True
            for i in range(row+1, n):
                if A[i, col] != 0:
                    q = A[i, col] // A[row, col]
                    A[i, :] = A[i, :] - q*A[row, :]
                    if A[i, col] != 0: done = False
            if done: row += 1; break
    return A[row:, m:]

perm_S3 = list(itertools.permutations(X))
if __name__ != '__main__':
    pass
def conj(perm, pi):
    r = rmap(perm); out = [None]*9
    for (x, y) in pairs:
        u, v = r[(x, y)]
        out[P[(pi[x], pi[y])]] = P[(pi[u], pi[v])]
    return tuple(out)

def main():
    classes, seen = [], set()
    for s in sols:
        if s in seen: continue
        orbit = {conj(s, pi) for pi in perm_S3}; seen |= orbit
        rep = min(orbit); r = rmap(rep)
        E = equations(r); M = gauge_matrix(r)
        fA, tA = invariants(E)
        (fK, tK), kerrank = moduli_invariants(E, M)
        inv = all(r[r[p]] == p for p in pairs)
        nondeg_l = all(len({r[(x, y)][0] for y in X}) == 3 for x in X)
        nondeg_r = all(len({r[(x, y)][1] for x in X}) == 3 for y in X)
        classes.append(dict(rep=list(rep), orbit_size=len(orbit), involutive=inv,
                            nondegenerate=nondeg_l and nondeg_r, n_equations=E.rows,
                            solution_torus_dim=fA, solution_torsion=tA,
                            moduli_dim=fK, moduli_torsion=tK, gauge_rank=M.rank()))
    for c in classes:
        r = rmap(c['rep'])
        c['acc_up_to_relabeling'] = any(all(pi[x]+pi[y] == pi[r[(x, y)][0]]+pi[r[(x, y)][1]] for (x, y) in pairs)
                                        for pi in itertools.permutations(range(3)))
    json.dump(classes, open('classes.json', 'w'), indent=1)
    rows = ["| # | r (images of 00,01,...,22 as base-3 index) | maps | involutive | nondegenerate | ACC | solution torus dim | torsion | moduli dim | moduli torsion |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for k, c in enumerate(classes, 1):
        rows.append(f"| {k} | {c['rep']} | {c['orbit_size']} | {'yes' if c['involutive'] else 'no'} | {'yes' if c['nondegenerate'] else 'no'} | "
                    f"{'yes' if c['acc_up_to_relabeling'] else 'no'} | {c['solution_torus_dim']} | {c['solution_torsion'] or '-'} | {c['moduli_dim']} | {c['moduli_torsion'] or '-'} |")
    open('classes.md', 'w').write('\n'.join(rows) + '\n')
    print(len(classes), "classes of set-theoretic braided bijections under S_3 (", sum(c['orbit_size'] for c in classes), "maps )")
    for c in classes:
        print(c['rep'], 'orb', c['orbit_size'], 'inv' if c['involutive'] else '   ', 'ND' if c['nondegenerate'] else '  ',
              'eqs', c['n_equations'], 'torus', c['solution_torus_dim'], c['solution_torsion'], '| moduli', c['moduli_dim'], c['moduli_torsion'])


if __name__ == '__main__':
    main()
