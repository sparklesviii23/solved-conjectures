from math import gcd
from itertools import product
for q in range(1,151,2):
    if gcd(q,3)==1:
        assert {(r,c) for r in range(q+1) for c in range(4) if 3*r==q*c}=={(0,0),(q,3)}
    else:
        for n in ((q-1)//2, (q+1)//2):
            assert all((c*n)%3 for c in (1,2))
for rows in product(range(5), repeat=3):
    if sum(rows)%3:
        usable=[i for i in range(3) if rows.count(rows[i])>=2]
        assert len(usable) in (0,2)
print('75 odd packet orders and 125 row-count triples passed')
