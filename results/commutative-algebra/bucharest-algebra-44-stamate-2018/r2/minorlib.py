"""minorlib.py -- identify minors of a symbolic matrix as +- monomial * product of generators."""
import itertools, sympy as sp
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from symres import *
def divide_mono(p, mono_exp):
    return Pol({tuple(sp.expand(a - b) for a, b in zip(k, mono_exp)): v for k, v in p.d.items()})
def ident(p, gens, maxprod=2):
    """return (sign, monomial exponent, tuple of generator names) with p = sign*x^m*prod g, or None"""
    names = list(gens)
    for r in range(1, maxprod + 1):
        for combo in itertools.combinations_with_replacement(names, r):
            q = Pol({(0, 0, 0, 0): 1})
            for nme in combo: q = q * gens[nme]
            if len(q.d) != len(p.d): continue
            # match the lexicographically-first term of q against each term of p
            kq, vq = next(iter(q.d.items()))
            for kp, vp in p.d.items():
                m = tuple(sp.expand(a - b) for a, b in zip(kp, kq)); s = vp * vq
                if s not in (1, -1): continue
                cand = Pol({tuple(a + b for a, b in zip(k, m)): s * v for k, v in q.d.items()})
                if (cand - p).iszero(): return (s, m, combo)
    return None
