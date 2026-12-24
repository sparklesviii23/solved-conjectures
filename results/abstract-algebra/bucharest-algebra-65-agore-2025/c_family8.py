"""Build every Hopf brace found by c_search8.py (m = 0, l3 = 1, l2 = +-1, l0, l1 from the Groebner basis)
and run, for each, (a) the brace test of the full 2Halg product P = B ⊓ B on generic comodules and
(b) the join test (J) on comodules of E_tens, E_diag and their . / o products.
"""
import itertools, sys
import numpy as np
import sympy as sp
from c_engine import Brace, LComod, tens, diag, dot, circ, dual, defect_search
import c_search8 as S8

n = S8.n


def lin_rel(case_dot, case_circ, swap, l2):
    l3 = 1
    # read l0, l1 off the Groebner bases printed by c_search8.py
    table = {
        ('H8c', 'H8c', False): None, ('H8c', 'H8c', True): None,
        ('H8c', 'H8a', False): (-l2, -l3), ('H8c', 'H8a', True): (l3, l2),
        ('H8a', 'H8c', False): (-l3, -l2), ('H8a', 'H8c', True): (l2, l3),
        ('H8a', 'H8a', False): (l3, l2), ('H8a', 'H8a', True): (-l2, -l3),
    }
    return table[(case_dot, case_circ, swap)]


def build(dname, cname, swap, L):
    MD = S8.table(dname == 'H8a')
    MC0 = S8.table(cname == 'H8a')
    Pm = S8.phi_matrix(swap, L, [0, 0, 0, 0])
    Pi = Pm.inv()
    vec = lambda i: sp.Matrix([1 if r == i else 0 for r in range(n)])
    MDd = [[{k: c for k, c in enumerate(MD[i][j]) if c} for j in range(n)] for i in range(n)]
    MC = [[{} for _ in range(n)] for _ in range(n)]
    for i, j in itertools.product(range(n), repeat=2):
        r = Pm * S8.mulvec(MC0, Pi * vec(i), Pi * vec(j))
        MC[i][j] = {k: int(r[k]) for k in range(n) if r[k] != 0}
    St = S8.antipode(MD)
    S = [{k: c for k, c in enumerate(St[j]) if c} for j in range(n)]
    DEL = S8.DEL
    names = [('h' if i else '') + ('g' if j else '') + ('x' if k else '') or '1'
             for (i, j, k) in (S8.trip[u] for u in range(n))]
    return Brace(n, MDd, MC, DEL, S, names)


def classify(B):
    """is o equal to . or to op(.) ?"""
    triv = all(B.MC[i][j] == B.MD[i][j] for i in range(n) for j in range(n))
    op = all(B.MC[i][j] == B.MD[j][i] for i in range(n) for j in range(n))
    return 'trivial' if triv else 'op' if op else 'other'


def comods(B):
    triv = B.trivial()
    sub = {nm: B.regular(B.subcomodule(B.names.index(nm))) for nm in ('x', 'hx')}
    Pm = np.array([[1, 1], [1, 2]], dtype=object); Pi = np.array([[2, -1], [-1, 1]], dtype=object)
    conj = lambda R: [Pm.dot(m).dot(Pi) for m in R]
    fam = {
        'T(x,1)': ('tens', tens(B, sub['x'], triv)), 'T(1,x)': ('tens', tens(B, triv, sub['x'])),
        'T(hx,1)': ('tens', tens(B, sub['hx'], triv)), 'T(1,hx)': ('tens', tens(B, triv, sub['hx'])),
        'D(x)': ('diag', diag(B, sub['x'])), 'D(hx)': ('diag', diag(B, sub['hx'])),
    }
    gen = {
        'G(x,x~)': LComod(B, sub['x'], conj(sub['x'])), 'G(x,hx~)': LComod(B, sub['x'], conj(sub['hx'])),
        'G(hx,x~)': LComod(B, sub['hx'], conj(sub['x'])),
    }
    return fam, gen


if __name__ == '__main__':
    seen = []
    for dname, cname, swap in itertools.product(('H8c', 'H8a'), ('H8c', 'H8a'), (False, True)):
        for l2 in (1, -1):
            rel = lin_rel(dname, cname, swap, l2)
            if rel is None:
                continue
            L = [rel[0], rel[1], l2, 1]
            B = build(dname, cname, swap, L)
            ok, bad = B.check()
            key = (dname, str(B.MC))
            if key in seen:
                continue
            seen.append(key)
            kind = classify(B)
            print(f'=== . = {dname}, o ~ {cname}, swap={swap}, l = {L}: hopf ok {ok}, brace failures {bad}, type {kind}')
            if bad or kind != 'other':
                continue
            fam, gen = comods(B)
            gh = 0
            for (a, V1), (b, V2), (c, V3) in itertools.product(gen.items(), repeat=3):
                w, D, kd = defect_search(V1, V2, V3)
                if w is not None:
                    gh += 1
            print('   generic P triples with defect:', gh, 'of', len(gen) ** 3)
            # join test with products
            ext = dict(fam)
            for (a, (ka, Va)), (b, (kb, Vb)) in itertools.product(fam.items(), repeat=2):
                if ka != kb and Va.d * Vb.d <= 4:
                    ext[f'{a}.{b}'] = ('prod', dot(Va, Vb))
                    ext[f'{a}o{b}'] = ('prod', circ(Va, Vb))
            hits = 0
            tested = 0
            import random
            random.seed(1)
            allt = [t for t in itertools.product(ext.items(), repeat=3)
                    if t[0][1][1].d ** 3 * t[1][1][1].d * t[2][1][1].d <= 4 ** 3 * 4
                    and len({t[0][1][0], t[1][1][0], t[2][1][0]}) > 1]
            random.shuffle(allt)
            NS = int(sys.argv[1]) if len(sys.argv) > 1 else 300
            for (a, (ka, V1)), (b, (kb, V2)), (c, (kc, V3)) in allt[:NS]:
                tested += 1
                w, D, kd = defect_search(V1, V2, V3, maxdim=3000)
                if w is not None:
                    hits += 1
                    print(f'   JOIN DEFECT ({a},{b},{c}) word {w}', flush=True)
            print('   join triples tested', tested, 'hits', hits, flush=True)
