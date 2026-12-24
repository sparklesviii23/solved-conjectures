"""Join test (J) in P = T(H4) ⊓ O(H4) (and O ⊓ T) for the two brace sub-objects
   E1 = E_tens = i1(B1) i2(B2)                      (image of B1 ⊗ B2)
   E2 = Gamma   = image of B1 under (id, q),  q : H4 -> kZ2 ⊂ H4  (g -> g, x -> 0), a brace map B1 -> B2
Slots: E1-comodules (V' ⊗ V'' with independent coactions), E2-comodules (V with copy-2 coaction pushed
along q), and . / o products of the two kinds (comodules of the generated sub-2Halg).
"""
import itertools, sys
import numpy as np
from c_engine import Pair, LComod, tens, dot, circ, defect_search
from c_sanity_h4 import T, O


def qpush(B, R):
    """copy-2 coaction (id ⊗ q) rho : rho(e^k) for k in {1,g} (q-dual: e^1 -> e^1 + ..)"""
    # q(1)=1, q(g)=g, q(x)=0, q(gx)=0 ; dual q^*(e^k) = e^k∘q :  e^1∘q = e^1 + e^x? no: (e^k∘q)(e_j) = e^k(q(e_j))
    n = B.n
    qm = {0: {0: 1}, 1: {1: 1}, 2: {}, 3: {}}     # q(e_j) = sum qm[j][k] e_k
    out = []
    for k in range(n):
        acc = np.zeros_like(R[0])
        for j in range(n):
            c = qm[j].get(k, 0)
            if c:
                acc = acc + c * R[j]
        out.append(acc)
    return out


def run(B1, B2, label, NS):
    L = Pair(B1, B2)
    triv = B1.trivial()
    Cx = B1.regular(B1.subcomodule(2))
    reg = B1.regular()
    fam = {
        'T(x,1)': ('tens', tens(L, Cx, triv)), 'T(1,x)': ('tens', tens(L, triv, Cx)),
        'T(x,x)': ('tens', tens(L, Cx, Cx)),
        'G(x)': ('graph', LComod(L, Cx, qpush(B1, Cx))),
        'G(reg)': ('graph', LComod(L, reg, qpush(B1, reg))),
    }
    ext = dict(fam)
    for (a, (ka, Va)), (b, (kb, Vb)) in itertools.product(fam.items(), repeat=2):
        if ka != kb and Va.d * Vb.d <= 4:
            ext[f'{a}.{b}'] = ('prod', dot(Va, Vb))
            ext[f'{a}o{b}'] = ('prod', circ(Va, Vb))
    allt = [t for t in itertools.product(ext.items(), repeat=3)
            if t[0][1][1].d ** 3 * t[1][1][1].d * t[2][1][1].d <= 4 ** 3 * 4]
    import random
    random.seed(2)
    random.shuffle(allt)
    hits = unif = 0
    for (a, (ka, V1)), (b, (kb, V2)), (c, (kc, V3)) in allt[:NS]:
        w, D, kd = defect_search(V1, V2, V3, maxdim=4000)
        if w is not None:
            if len({ka, kb, kc}) == 1 and ka != 'prod':
                unif += 1
            hits += 1
            print(f'{label} DEFECT ({a},{b},{c}) word {w} entries {int((D != 0).sum())}', flush=True)
    print(label, 'tested', min(NS, len(allt)), 'hits', hits, 'uniform-kind hits (must be 0)', unif, flush=True)


if __name__ == '__main__':
    NS = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    run(T, O, 'T⊓O', NS)
    run(O, T, 'O⊓T', NS)
