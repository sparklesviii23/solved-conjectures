"""Exact certificates in Z[a], a^5=2. Each column is multiplication by one element."""
import itertools
import json
from harness_cache import cached_exact


def norm(cs):
    matrix = [[cs[(i-j) % 5] * (2 if i < j else 1) for j in range(5)] for i in range(5)]
    det = 1
    for k in range(4):
        pivot = next((i for i in range(k,5) if matrix[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            matrix[k], matrix[pivot] = matrix[pivot], matrix[k]
            det = -det
        old = 1 if k == 0 else matrix[k-1][k-1]
        for i in range(k+1,5):
            for j in range(k+1,5):
                matrix[i][j] = (matrix[k][k]*matrix[i][j]-matrix[i][k]*matrix[k][j]) // old
    return det*matrix[-1][-1]


def certificates(params):
    found = {}
    units = []
    for cs in itertools.product(range(-1,2), repeat=5):
        n = norm(cs)
        if abs(n) in (7,13):
            found.setdefault(str(abs(n)),cs)
        if abs(n) == 1:
            units.append(cs)
    return dict(primes=found, units=units)


ONE = (1,0,0,0,0)
E = (-1,1,0,0,0)
F = (1,1,0,1,0)


def mul(a,b,q):
    out = [0]*5
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            carry,k = divmod(i+j,5)
            out[k] += x*y*2**carry
    return tuple(x % q for x in out)


def evaluate(cs,r,q):
    return sum(c*pow(r,i,q) for i,c in enumerate(cs)) % q


def conditions(params):
    twists = {}
    for i,j in itertools.product(range(3), repeat=2):
        t = ONE
        for unit in [E]*i + [F]*j:
            t = mul(t,unit,9)
        twists[i,j] = t
    cubes = {mul(mul(g,g,9),g,9) for g in itertools.product(range(3),repeat=5)}
    residues = {}
    for (i,j),t in twists.items():
        outputs = [mul(c,t,9) for c in cubes]
        residues[f"{i},{j}"] = sorted({v[0] for v in outputs if v[1:] == (1,0,0,0)})
    tests = []
    for q in range(7,params["bound"]+1,6):
        if any(q%d==0 for d in range(2,int(q**0.5)+1)):
            continue
        for r in range(q):
            if pow(r,5,q) == 2:
                chi = [pow(evaluate(v,r,q),(q-1)//3,q) for v in (E,F)]
                tests.append([q,r,*chi])
    return {"at_9":residues, "characters":tests}


if __name__ == "__main__":
    print(json.dumps({
        "norms": cached_exact(certificates, {}, inputs=["harness_cache.py"]),
        "local": cached_exact(conditions, {"bound": 43}, inputs=["harness_cache.py"])
    },indent=2))
