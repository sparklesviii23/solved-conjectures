from itertools import permutations, combinations, product
P = list(permutations(range(3)))
rectangle = 0
for p, (i,j), (a,b) in product(P, combinations(range(3),2), combinations(range(3),2)):
    assert (p[i]==a)-(p[i]==b)-(p[j]==a)+(p[j]==b) != 0
    rectangle += 1
w = (1,-1,-1,1)
for bits in product((0,1), repeat=4):
    edges = [i for i in range(4) if bits[i]]
    if sum(w[i] for i in edges)==0 and len(edges)==2:
        i,j=edges
        assert i//2==j//2 or i%2==j%2
    if sum(w[i] for i in edges)==0:
        assert len(edges) in (0,2,4)
for p,q,j,k in product(P,P, range(3),range(3)):
    if p.index(j)!=q.index(k):
        assert sum((p[i]==j)==(q[i]==k) for i in range(3))==1
for c in range(1,101):
    assert 2**(2*c)*3**(2*c)>2**(2*c)*6**c
print(f'{rectangle} rectangle checks, all 16 link patterns and 324 star fibers passed')
