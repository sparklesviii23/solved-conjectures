"""Direct adversary against a Y-adapted rule (floating point): minimise over Y the best payoff the rule achieves,
F(Y) = max over the distinct triples of payoff(rule(T, Y), Y), at v = 3/4. CMA-ES from the unrestricted saddle Y,
the polar+pair saddle Y and random Y.  argv: rule (A | J1 | B+), evals."""
import sys, json
from itertools import combinations
import numpy as np
from lock import hesse
from lib56 import bases56
from game import *
from rules import sets
TAU = 1/12; RULE = sys.argv[1]; EV = int(sys.argv[2])
def to_y(z, n):
    z = z.reshape(n, 4); r = np.linalg.norm(z[:, 1:], axis=1); a = r + z[:, 0]**2; y = np.c_[a, z[:, 1:]]; return y/(2*a.sum())
def from_y(y): return np.c_[np.sqrt(np.maximum(y[:, 0] - np.linalg.norm(y[:, 1:], axis=1), 0)), y[:, 1:]].ravel()
def F(R, y):
    Yh = lift(R, y); g = 2*TAU*y[:, 0]; best = -9.
    for T in combinations(range(len(R)), 3):
        if RULE == "A": U = rule_A(R, Yh, T); l = loss(U, Yh[list(T)])
        elif RULE == "J1": U = rule_J1(R, Yh, T); l = loss(U, Yh[list(T)])
        else: l = rule_B(R, Yh, T, plus=True)[0]
        best = max(best, g[list(T)].sum() - l)
    return best
def run(job):
    import cma
    si, start = job; name, R = ALL[si]; n = len(R); rng = np.random.default_rng(10*si + start); lib = bases56(R)
    if start == 0: y0 = cg(R, TAU, lib, rng)[2]; sig = 0.02
    elif start == 1: y0 = master(R, lib, TAU)[1]; sig = 0.02
    else: y0 = to_y(rng.normal(size=4*n), n); sig = 0.1
    z0 = from_y(y0)*np.sqrt(2*y0[:, 0].sum()); f = lambda z: F(R, to_y(z, n))
    es = cma.CMAEvolutionStrategy(z0/np.linalg.norm(z0), sig, {'seed': 1 + 10*si + start, 'verbose': -9, 'maxfevals': EV, 'popsize': 16}); es.optimize(f)
    return dict(set=name, start=("unrestricted saddle", "polar+pair saddle", "random", "random")[start], F0=float(f(z0/np.linalg.norm(z0))), Fmin=float(es.result.fbest), y=to_y(es.result.xbest, n).tolist())
ALL = sets("fail") + sets("hesse")[:1]
if __name__ == "__main__":
    from multiprocessing import Pool
    jobs = [(si, st) for si in range(len(ALL)) for st in range(4)]
    with Pool(5) as p: out = p.map(run, jobs)
    for r in out: print("rule %-2s | %-28s | start %-20s | payoff at start %+.5f | lowest payoff found %+.5f %s" % (RULE, r["set"], r["start"], r["F0"], r["Fmin"], "RULE LOSES" if r["Fmin"] < 0 else ""), flush=True)
    json.dump(out, open("rule_adv_%s.json" % RULE, "w"))
