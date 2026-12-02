from itertools import product

def test(word, p):
    lines = [(1,i) for i in range(p)] + [(0,1)]
    evaluated = []
    for a,b in lines:
        primitive, bad = True, []
        for i in reversed(range(len(word))):
            d = word[i]
            if (d==1 or d>p) and d*b%p==0:
                bad.append(i)
            a,b = (-a+d*b)%p, a
            primitive &= bool(a or b)
        evaluated.append((primitive,bad))
    direct = sum(primitive and not bad for primitive,bad in evaluated)
    last = max((i for i,d in enumerate(word) if d%p==0),default=-1)
    if last < 0:
        predicted = p+1-sum(bool(bad) for _,bad in evaluated)
    else:
        viable = [bad for primitive,bad in evaluated if primitive]
        if not viable:
            predicted = 0
        else:
            assert len(viable)==p
            early = [any(i<last for i in bad) for bad in viable]
            assert all(x==early[0] for x in early)
            predicted = 0 if early[0] else p-sum(any(i>last for i in bad) for bad in viable)
    assert direct==predicted
    return direct

checks = fatal = 0
for n in range(1,6):
    for w in product((1,2,3,5),repeat=n):
        for p in (2,3,5,7):
            fatal += test(w,p)==0
            checks += 1
assert (checks,fatal)==(5456,1325)
print(f"{checks} exact local checks; {fatal} fatal word-prime pairs")
