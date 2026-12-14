"""Exact projective counts, by incidence recursion and by direct assignment."""
from itertools import product, combinations
from functools import lru_cache

lines = tuple((i,(i+1)%7,(i+3)%7) for i in range(7))
assert len({tuple(sorted(pair)) for row in lines for pair in combinations(row,2)}) == 21
neighbors = [set(row) for row in lines]
for i,row in enumerate(neighbors):
    assert [j for j in range(7) if {j,(j+1)%7} <= row] == [i]

def partitions(a=(0,)):
    if len(a)==7:
        if a[0]!=a[-1]:
            yield a
        return
    for v in range(max(a)+2):
        if v != a[-1]:
            yield from partitions(a+(v,))

def merge(blocks):
    pending = [frozenset(b) for b in blocks if len(set(b)) >= 3]
    out = []
    while pending:
        b = pending.pop()
        for c in out:
            if len(b & c) >= 2:
                out.remove(c)
                pending.append(b | c)
                break
        else:
            out.append(b)
    return tuple(sorted(tuple(sorted(b)) for b in out))

def frame(q):
    n=q*q+q+1
    return n*(n-1)*(n-q-1)*(n-3*q)

def by_recursion(q, even):
    n=q*q+q+1

    @lru_cache(None)
    def count(k,lineset):
        if not lineset:
            ans = 1
            for i in range(k):
                ans *= n-i
            return ans
        v = min(range(k),key=lambda j:sum(j in b for b in lineset))
        through = [tuple(x for x in b if x!=v) for b in lineset if v in b]
        if len(through)>2:
            assert k==7 and len(lineset)==7 and all(len(b)==3 for b in lineset)
            ans = n
            for i in range(7):
                ans *= q+1-i
            return ans + even*frame(q)
        rest = [tuple(x for x in b if x!=v) for b in lineset]
        def sub(extra=()):
            return count(k-1,merge([[x-(x>v) for x in b] for b in rest+list(extra)]))
        if not through:
            return (n-k+1)*sub()
        if len(through)==1:
            ans = (q+1)*sub()
        else:
            ans = sub()+q*sub([through[0]+through[1]])
        for i in range(k):
            if i!=v:
                ans -= sub([b+(i,) for b in through])
        return ans

    ans = 0
    for a in partitions():
        triples = [tuple(a[i] for i in b) for b in lines]
        for mask in range(128):
            blocks = [b for i,b in enumerate(triples) if mask>>i & 1]
            ans += (q*q-1)**(7-len(blocks))*count(max(a)+1,merge(blocks))
    return ans

def direct(q):
    # For q prime, normalize projective representatives and fix the first
    # two distinct points by transitivity. Count choices off each line
    # directly, requiring the auxiliary point to differ from the third.
    points = [p for p in product(range(q),repeat=3)
              if next((v for v in p if v),0)==1]
    n = len(points)
    def det(x,y,z):
        a,b,c = x
        d,e,f = y
        g,h,i = z
        return (a*(e*i-f*h)+b*(f*g-d*i)+c*(d*h-e*g))%q
    tab = {(i,j,k):sum(t!=k and det(x,y,z)!=0 for t,z in enumerate(points))
           for i,x in enumerate(points) for j,y in enumerate(points) if i!=j
           for k in range(n)}
    ans = 0
    for rest in product(range(n),repeat=5):
        a = (0,1)+rest
        if any(a[i]==a[(i+1)%7] for i in range(1,7)):
            continue
        ways = 1
        for i,j,k in lines:
            ways *= tab[a[i],a[j],a[k]]
        ans += ways
    return ans*n*(n-1)

for q in (2,3):
    odd_part = by_recursion(q,0)
    with_frame = by_recursion(q,1)
    assert with_frame-odd_part == frame(q)
    actual = direct(q)
    assert actual == (with_frame if q==2 else odd_part)
    print("q =",q,"projective assignments =",actual,
          "polynomial part =",odd_part,"frame count =",frame(q))
