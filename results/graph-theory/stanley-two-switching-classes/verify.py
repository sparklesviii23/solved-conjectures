#!/usr/bin/env python3
"""Exact, exhaustive verification; Python 3.9+ standard library only."""
from collections import Counter

N = 16
M = [0, 2, 3, 1]
INV = [0, 3, 1, 2]
C = [1,-1,-1,-1]

def seidel(a,b):
    q = [[0]*N for _ in range(N)]
    inv = list(range(4))
    for i in range(3):
        for x in range(4):
            for y in range(4):
                z = inv[x ^ y]
                q[4*i+x][4*i+y] = a[z]
                j = (i+1)%3
                q[4*i+x][4*j+y] = q[4*j+y][4*i+x] = b[z]
                q[4*i+x][12+y] = q[12+y][4*i+x] = C[z]
        inv = [INV[z] for z in inv]
    for x in range(4):
        for y in range(4):
            q[12+x][12+y] = -int(x != y)
    assert all(q[i][i] == 0 and all(q[i][j] == q[j][i] in [-1,1]
               for j in range(N) if j != i) for i in range(N))
    return q

def anchor(q,t):
    v = [x for x in range(N) if x != t]
    return [[q[t][i]*q[i][j]*q[t][j] for j in v] for i in v]

def iso_count(a,b):
    # Simultaneous individualization–refinement with a shared color dictionary.
    # At each split, every isomorphism must map the chosen vertex into its
    # corresponding color class. At leaves verify the full matrix.
    n = len(a)
    def visit(c,d):
        while True:
            kinds = sorted(set(c))
            def sig(q,s,i):
                return s[i],tuple(sum(q[i][j] == 1 and s[j] == z
                                      for j in range(n)) for z in kinds)
            u = [sig(a,c,i) for i in range(n)]
            v = [sig(b,d,i) for i in range(n)]
            if Counter(u) != Counter(v): return 0
            key = {s:i for i,s in enumerate(sorted(set(u)))}
            cn,dn = [key[s] for s in u],[key[s] for s in v]
            c,d = cn,dn
            if len(key) == len(kinds): break
        counts = Counter(c)
        repeated = sorted((size,k) for k,size in counts.items() if size > 1)
        if not repeated:
            p = [d.index(k) for k in c]
            return int(all(a[i][j] == b[p[i]][p[j]]
                           for i in range(n) for j in range(n)))
        _,k = repeated[0]
        h = max(c)+1
        x = c.index(k)
        c = c.copy(); c[x] = h
        answer = 0
        for y in range(n):
            if d[y] == k:
                d1 = d.copy(); d1[y] = h
                answer += visit(c,d1)
        return answer
    return visit([0]*n,[0]*n)

def group():
    answer = []
    m = list(range(4))
    for k in range(3):
        for s in range(4):
            answer.append(tuple(4*((i+k)%3 if i<3 else 3)+(m[x]^s)
                                for i in range(4) for x in range(4)))
        m = [M[x] for x in m]
    return answer

def verify_decks(perms):
    limit = 1 << N
    ids = [-1]*limit
    reps = []
    sizes = Counter()
    for s in range(limit):
        if ids[s] != -1: continue
        reps.append(s)
        orb = set()
        for p in perms:
            t = sum(((s>>i)&1)<<p[i] for i in range(N))
            orb.update((t,t^(limit-1)))
        assert min(orb) == s and all(ids[t] == -1 for t in orb)
        for t in orb: ids[t] = s
        sizes[len(orb)] += 1
    assert -1 not in ids
    ds = {tuple(sorted(ids[s^(1<<i)] for i in range(N))) for s in reps}
    assert len(reps) == len(ds) == 2816
    assert sizes == {2:2,6:10,8:30,12:112,24:2662}
    print(f"{len(ids)} switch masks, {len(reps)} orbits, {len(ds)} distinct decks")
    print("Orbit size histogram:", sorted(sizes.items()))

def eigenvalue_multiplicity(q, lam):
    # Newton identities for the coefficients of det(x I - Q).
    n = len(q)
    power = [[int(i == j) for j in range(n)] for i in range(n)]
    trace = [n]
    for _ in range(n):
        power = [[sum(power[i][k]*q[k][j] for k in range(n))
                  for j in range(n)] for i in range(n)]
        trace.append(sum(power[i][i] for i in range(n)))
    coeff = [1]
    for k in range(1,n+1):
        num = -sum(coeff[k-j]*trace[j] for j in range(1,k+1))
        assert num % k == 0
        coeff.append(num//k)
    mult = 0
    while len(coeff) > 1:
        quotient = [coeff[0]]
        for a in coeff[1:-1]:
            quotient.append(a + lam*quotient[-1])
        if coeff[-1] + lam*quotient[-1] != 0:
            break
        coeff = quotient
        mult += 1
    return mult

def main():
    ps = group()
    assert len(set(ps)) == 12 and all(sorted(p) == list(range(N)) for p in ps)
    assert all(tuple(p[x] for x in r) in ps for p in ps for r in ps)
    for name,a,b in [
      ("A",[0,1,-1,-1],[-1,-1,1,-1]),
      ("B",[0,1,1,-1],[-1,1,-1,-1]),
    ]:
        q = seidel(a,b)
        assert all(q[i][j] == q[p[i]][p[j]] for p in ps
                   for i in range(N) for j in range(N))
        lam, expected = (1,2) if name == "A" else (3,5)
        assert eigenvalue_multiplicity(q,lam) == expected
        if name == "B": assert eigenvalue_multiplicity(q,1) == 0
        print(f"Example {name}: eigenvalue {lam} has multiplicity {expected}")
        at0 = anchor(q,0)
        row = [iso_count(at0,anchor(q,t)) for t in range(N)]
        assert row == [1]*12+[0]*4
        print(f"Example {name}: anchored isomorphism counts = {row}")
    verify_decks(ps)

if __name__ == '__main__':
    main()
