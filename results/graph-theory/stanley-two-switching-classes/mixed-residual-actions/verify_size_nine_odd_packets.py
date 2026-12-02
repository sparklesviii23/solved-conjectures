from itertools import permutations, combinations
for p in permutations(range(3)):
    for (i,j),(a,b) in __import__('itertools').product(combinations(range(3),2),repeat=2):
        assert (p[i]==a)-(p[i]==b)-(p[j]==a)+(p[j]==b)
def turn(v):
    x,y=v
    return -y%3,x
remaining={(x,y) for x in range(3) for y in range(3)}
orbits=[]
while remaining:
    v=min(remaining); o=set()
    while v not in o:
        o.add(v);v=turn(v)
    remaining-=o;orbits.append(o)
assert sorted(map(len,orbits))==[1,4,4]
for o in orbits:
    assert {(-x%3,y) for x,y in o}==o
for x,y in ((1,0),(0,1),(1,1),(1,2)):
    a,b=turn((x,y))
    assert (x*b-y*a)%3
print('54 rectangle contrasts, three quarter-turn orbits and four line checks passed')
