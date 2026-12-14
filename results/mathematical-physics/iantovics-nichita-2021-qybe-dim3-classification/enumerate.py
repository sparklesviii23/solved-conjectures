"""Enumerate all bijections r of X^2, X = {0,1,2}, satisfying the braid relation r12 r23 r12 = r23 r12 r23."""
import itertools, json, time
X = range(3)
pairs = [(x, y) for x in X for y in X]
def braid_ok(r):
    for x in X:
        for y in X:
            for z in X:
                a, b = r[(x, y)]; c, d = r[(b, z)]; e, f = r[(a, c)]
                l = (e, f, d)
                a2, b2 = r[(y, z)]; c2, d2 = r[(x, a2)]; e2, f2 = r[(d2, b2)]
                if l != (c2, e2, f2): return False
    return True
t = time.time(); sols = []
for perm in itertools.permutations(range(9)):
    r = {pairs[i]: pairs[perm[i]] for i in range(9)}
    if braid_ok(r): sols.append(perm)
print(len(sols), "solutions", round(time.time()-t, 1), "s")
json.dump(sols, open('settheoretic_bijective_n3.json', 'w'))
