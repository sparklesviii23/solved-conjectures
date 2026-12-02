from itertools import combinations, permutations, product
from fractions import Fraction

def rank(a):
    a = [list(map(Fraction,row)) for row in a]
    j = 0
    for i in range(len(a[0])):
        k = next((k for k in range(j,len(a)) if a[k][i]), None)
        if k is None:
            continue
        a[j],a[k] = a[k],a[j]
        for k in range(j+1,len(a)):
            q = a[k][i]/a[j][i]
            if q:
                a[k] = [x-q*y for x,y in zip(a[k],a[j])]
        j += 1
        if j==len(a):
            break
    return j

nreg = 0
for bit in product((0,1), repeat=9):
    row = [sum(bit[3*i:3*i+3]) for i in range(3)]
    col = [sum(bit[i::3]) for i in range(3)]
    if len(set(row+col)) != 1:
        continue
    nreg += 1
    if row[0] in (0,3):
        assert len(set(bit))==1
    else:
        exceptional = 1 if row[0]==1 else 0
        pairs = [(i,j) for i in range(3) for j in range(3) if bit[3*i+j]==exceptional]
        assert len({i for i,_ in pairs})==len({j for _,j in pairs})==3
        assert tuple(dict(pairs)[i] for i in range(3)) in tuple(permutations(range(3)))
assert nreg == 14
for q in (3,5,7,9):
    k=(q-1)//2
    lows=[set(c) for c in combinations(range(q),k)]
    highs=[set(c) for c in combinations(range(q),k+1)]
    assert len(lows)==len(highs)
    M=[[int(a<b) for b in highs] for a in lows]
    assert rank(M)==len(highs)
print("512 binary triple matrices audited; 14 regular; middle maps q=3,5,7,9 full rank")
