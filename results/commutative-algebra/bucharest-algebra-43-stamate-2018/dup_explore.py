# numerical duplication D = 2S u (2E+b) for 3-generated S and ideals E = (x1,..,xk)+S
import itertools, sys
from nsg import NS
best = {}
for a in range(3, 12):
  for b2 in range(a+1, 2*a+4):
    for c in range(b2+1, 3*a+4):
      try: S = NS([a,b2,c])
      except AssertionError: continue
      if S.e != 3: continue
      elems = [x for x in range(0, S.F+2*a) if S.inH(x)][:12]
      for k in (1,2,3):
        for E in itertools.combinations(elems, k):
          bb = [x for x in range(S.F+1, S.F+2*a+3) if S.inH(x) and x % 2 == 1][:1]
          for bodd in bb:
            D = NS([2*x for x in S.gens] + [2*x + bodd for x in E])
            if D.e > 7: continue
            AS, NG = D.AS(), D.NG()
            for prop, ok in (("AS", AS), ("NG", NG)):
              if ok:
                key = (D.e, prop)
                if D.t > best.get(key, (0,))[0]:
                  best[key] = (D.t, S.gens, E, bodd, D.gens)
for k in sorted(best): print(k, best[k])
