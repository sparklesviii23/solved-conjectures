# Search g = R T x|_D n, n nilpotent 5-dim (de Graaf list), D diagonal traceless,
# J of "pairing" type. Look for: exists closed theta with a positive d_theta-exact invariant (1,1) form,
# but no closed theta' with Q(theta') = d_theta' d^c_theta' 1 > 0.
import numpy as np, itertools, sys
from liealg import *

NIL = {
 'L52': [(1,2,3)], 'L53': [(1,2,3),(1,3,4)], 'L54': [(1,2,5),(3,4,5)],
 'L55': [(1,2,3),(1,3,5),(2,4,5)], 'L56': [(1,2,3),(1,3,4),(1,4,5),(2,3,5)],
 'L57': [(1,2,3),(1,3,4),(1,4,5)], 'L58': [(1,2,4),(1,3,5)], 'L59': [(1,2,3),(1,3,4),(2,3,5)],
}

def build(br, wts):
    n = 6
    C = np.zeros((n, n, n))
    for (i, j, k) in br:
        C[i, j, k] = 1; C[j, i, k] = -1
    for i in range(1, 6):
        C[0, i, i] = wts[i - 1]; C[i, 0, i] = -wts[i - 1]
    return C

def weight_space(br):
    rows = []
    for (i, j, k) in br:
        r = np.zeros(5); r[i-1] += 1; r[j-1] += 1; r[k-1] -= 1; rows.append(r)
    rows.append(np.ones(5))
    A = np.array(rows)
    u, s, vt = np.linalg.svd(A)
    r = (s > 1e-9).sum()
    return vt[r:].T

def pairings(idx):
    if not idx:
        yield []
        return
    a = idx[0]
    for b in idx[1:]:
        rest = [x for x in idx if x not in (a, b)]
        for p in pairings(rest):
            yield [(a, b)] + p

def Jmat(pairs, signs):
    J = np.zeros((6, 6))
    for (a, b), s in zip(pairs, signs):
        J[b, a] = s; J[a, b] = -s   # J e_a = s e_b, J e_b = -s e_a
    return J

def main():
  rng = np.random.default_rng(1)
  found = []
  for name, br in NIL.items():
      br0 = [(i, j, k) for (i, j, k) in br]
      W = weight_space(br0)
      if False:
          continue
      cand = [np.zeros(5)] + [W[:, k] for k in range(W.shape[1])] + [W @ rng.normal(size=W.shape[1]) for _ in range(4)]
      for wts in cand:
          if np.abs(wts).max() > 0: wts = wts / np.abs(wts).max()
          C = build(br0, wts)
          assert jacobi_ok(C)
          for pairs in pairings(list(range(6))):
              for signs in itertools.product([1, -1], repeat=3):
                  J = Jmat(pairs, signs)
                  if not nijenhuis_ok(C, J):
                      continue
                  Z = closed_1forms(C)
                  # sample closed thetas
                  ths = []
                  for _ in range(40):
                      v = Z @ rng.normal(size=Z.shape[1])
                      for lam in (0.3, 1, 3):
                          ths.append(lam * v / np.linalg.norm(v))
                  ex = max(best_exact(C, J, th, restarts=4)[0] for th in ths[:24])
                  if ex <= 1e-6:
                      continue
                  pot = -np.inf
                  for th in ths:
                      for lam in (1, 3, 10, 30, -1, -3, -10, -30):
                          q = Q(C, J, lam * th)
                          if not is11(q, J):
                              continue
                          g, asym = metric(q, J)
                          pot = max(pot, np.linalg.eigvalsh(g)[0])
                  tag = 'POT' if pot > 1e-9 else 'NO-POT'
                  print(name, np.round(wts, 3), pairs, signs, 'dimZ', Z.shape[1], 'exact', round(ex, 4), 'pot', round(pot, 4), tag, flush=True)
                  if tag == 'NO-POT':
                      found.append((name, wts, pairs, signs))
  print('candidates', len(found))

if __name__ == "__main__":
  main()
