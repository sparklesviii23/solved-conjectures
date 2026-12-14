"""Exact posterior checks. Vectors are kept sparse before probability encoding."""
from fractions import Fraction as Q
from itertools import combinations, count

def mean(weights):
    out = {}
    for p, vec in weights:
        if p:
            for i, t in vec.items():
                out[i] = out.get(i, 0) + p*t
    return {i: t for i, t in out.items() if t}

def norm2(vec):
    return sum(x*x for x in vec.values())

def squares(x, fresh):
    r = 4*x
    assert r == int(r) >= 0
    return {next(fresh): Q(2**(j//2), 2)
            for j in range(int(r).bit_length()) if int(r) >> j & 1
            for _ in range(1+j%2)}

def check(no):
    # Start with two vertices, target two, and add 18 universal vertices.
    n = k = 20
    M = 10**6*n**5
    L = M + 2*n
    s = Q(1, 2*n)
    fresh = count()
    labels = [next(fresh) for _ in range(n)]
    unit = next(fresh)
    cells = [{} for _ in range(n)]
    common = [{} for _ in range(n)]
    for i, j in combinations(range(n), 2):
        w = 2*k-1 + M*(no and (i,j) == (0,1))
        block = squares(Q(w, 2), fresh)
        for t, sign in ((i,1),(j,-1)):
            common[t].update(block)
            cells[t][(i,j)] = (s,{unit: sign})
    for i in range(n):
        common[i].update(squares(2*n*L*L-norm2(common[i]), fresh))
        cells[i]['c'] = (s,common[i])
        private = mean([(2, {labels[i]: L})] +
                       [(-2*p,z) for p,z in cells[i].values()])
        cells[i][i] = (Q(1,2),private)
        assert mean(cells[i].values()) == {labels[i]: L}
    C = 1+max(sum(abs(t) for t in v.values()) for row in cells
              for p,v in row.values())
    prior = [Q(1,3*n)]*n
    cols = list(dict.fromkeys(b for row in cells for b in row))
    for b in cols:
        pb = sum(row.get(b,(0,None))[0] for row in cells[:n])/n
        prior.append(2*pb/3)
        vec = {next(fresh): 8*C}
        cells.append({b:(Q(1,2),vec), ('new',b):(Q(1,2),vec)})
    assert sum(prior) == 1
    reverse = {}
    for a,row in enumerate(cells):
        assert sum(p for p,v in row.values()) == 1
        for b,(p,v) in row.items():
            reverse.setdefault(b, {})[a] = (prior[a]*p,v)
    for row in reverse.values():
        mass = sum(p for p,_ in row.values())
        for a,(p,v) in row.items():
            row[a] = (p/mass,v)

    def gap(table, x):
        assert sum(x.values()) == 1
        total = 0
        means, buckets = [], {}
        for a, t in x.items():
            row = table[a]
            mu = mean(row.values())
            means.append((t,mu))
            total += t*norm2(mu)
            for b,(p,v) in row.items():
                buckets.setdefault(b,[]).append((t*p,v))
        total -= norm2(mean(means))
        for items in buckets.values():
            if len(items) > 1:
                mass = sum(t for t,v in items)
                total -= sum(t*norm2(v) for t,v in items)-norm2(mean(items))/mass
        return total

    def uniform(indices):
        return {i: Q(1,len(indices)) for i in indices}

    for r in (2, 5, 11, 19, 20):
        x = uniform(range(r))
        val = gap(cells,x)
        pair = Q(r-1,2*r)
        assert val == s*((2*k-1)*pair + no*Q(M,r*r)-(r-1))
        assert (val < 0) == (not no and r == k)
    for p in (Q(1,100), Q(1,2), Q(99,100)):
        assert gap(cells, {0:p, n:1-p}) >= 0
        assert gap(reverse, {'c':p, ('new','c'):1-p}) >= 0
        assert gap(reverse, {'c':p, (0,1):1-p}) >= 0
    assert gap(cells,uniform([0,1,n,n+1,n+2])) >= 0
    assert gap(reverse,uniform(['c',0,1,(0,1),('new',0)])) >= 0
    print("Missing edge:", no, "uniform old gap:", gap(cells,uniform(range(n))))
    print("Checked 5 graph posteriors, 4 mixed row and 7 column posteriors.")

check(False)
check(True)
