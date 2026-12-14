from itertools import product,combinations


def proper(bits):
    return min(bits)!=max(bits)


for k in (3,4):
    edges = list(combinations(range(2*k-1),k))[1:]
    valid = [x for x in product(range(2),repeat=2*k-1)
             if all(proper([x[i] for i in e]) for e in edges)]
    assert valid == [(a,)*k+(1-a,)*(k-1) for a in range(2)]
for a,b,c,f in product(range(2),repeat=4):
    assert proper([a,b,c,f])==any(proper([a,b,u]) and proper([1-u,c,f]) for u in (0,1))
for x in product(range(2),repeat=3):
    assert proper(x)==all(proper((*x,y)) for y in (0,1))
for x in product(range(2),repeat=4):
    good = 10*max(x)-9
    bad = good+10*sum(x)-33
    assert (good>max(0,bad))==proper(x)
    assert good!=max(0,bad)
print("Both majority constructions, 16 clause assignments and all binary edge profiles passed.")
