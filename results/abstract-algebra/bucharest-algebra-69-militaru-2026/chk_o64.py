"""Selected groups of order 64 with Z(G) = C2^2 where an automorphism can move the kink:
the Sylow 2-subgroup of SU(3,4) (a Camina group, Aut transitive on Z\\1), Q8xQ8, Q8xD8, D8xD8.
Runs the rack/quandle analysis of chk_rq.py.  Usage: python -I chk_o64.py"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chk_core
from chk_core import *
import chk_rq

chk_core.automorphisms = automorphisms_bt
chk_rq.automorphisms = automorphisms_bt


def gf16_mul(a, b):
    r = 0
    for i in range(4):
        if (b >> i) & 1:
            r ^= a << i
    for i in range(7, 3, -1):
        if (r >> i) & 1:
            r ^= 0b10011 << (i - 4)
    return r


def gf16_pow(a, k):
    r = 1
    for _ in range(k):
        r = gf16_mul(r, a)
    return r


def su34_sylow():
    # matrices [[1,a,b],[0,1,a^4],[0,0,1]] over F16 with b + b^4 = a^5
    els = [(a, b) for a in range(16) for b in range(16) if b ^ gf16_pow(b, 4) == gf16_pow(a, 5)]
    assert len(els) == 64
    def mul(x, y):
        (a, b), (c, d) = x, y
        return (a ^ c, b ^ d ^ gf16_mul(a, gf16_pow(c, 4)))
    idx = {e: k for k, e in enumerate(els)}
    T = [[idx[mul(x, y)] for y in els] for x in els]
    return Grp(T)


def q8():
    i, j = q8_mats(3)
    G, _, _ = group_from_gens([i, j], lambda A, B: matmul(A, B, 3), ((1, 0), (0, 1)))
    return G


def d8():
    G, _, _ = group_from_gens([(1, 0), (0, 1)],
                              lambda u, v: ((u[0] + (v[0] if u[1] == 0 else -v[0])) % 4, (u[1] + v[1]) % 2), (0, 0))
    return G


def main():
    Q, D = q8(), d8()
    for name, G in (("Syl2(SU(3,4))", su34_sylow()), ("Q8xQ8", direct_product(Q, Q)),
                    ("Q8xD8", direct_product(Q, D)), ("D8xD8", direct_product(D, D))):
        G.check_axioms()
        t0 = time.time()
        r = chk_rq.analyse(G)
        print(name, "|Z|=%d" % popc(G.centre()), "Out=%d" % r["out"],
              "U'=%d%s" % (r["nU"], "+" if r.get("capped") else ""),
              "rack" if r["rack"] else "-", "quandle" if r["quandle"] else "-",
              "kink-moving" if not r["ztriv"] else "", "gapcases=%d" % r["gap"],
              "%.0fs" % (time.time() - t0), flush=True)


if __name__ == "__main__" and len(sys.argv) == 1:
    main()


def thm22():
    import chk_run, chk_named
    Q, D = q8(), d8()
    for name, G in (("Syl2(SU(3,4))", su34_sylow()), ("Q8xQ8", direct_product(Q, Q)),
                    ("Q8xD8", direct_product(Q, D))):
        TD = TypeData(G)
        print(name, "Thm2.2 applies:", chk_run.thm22_applies(G, TD),
              "Cor7 excludes:", chk_named.cor7_excludes(G),
              "Ucand Z∩H orders:", sorted({popc(TD.types[t][0] & TD.Z) for t in TD.Ucand}), flush=True)


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "thm22":
    thm22()
