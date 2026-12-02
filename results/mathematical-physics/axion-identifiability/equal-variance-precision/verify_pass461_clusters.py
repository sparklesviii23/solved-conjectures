from itertools import product
times=0
for gaps in product((0,1,2,100), repeat=5):
    xs=[0]
    for g in gaps:
        xs.append(xs[-1]+g)
    groups=[[xs[0]]]
    for g,x in zip(gaps,xs[1:]):
        if g==100: groups.append([])
        groups[-1].append(x)
    assert all(max(a)-min(a)<=10 for a in groups)
    assert all(min(b)-max(a)==100 for a,b in zip(groups,groups[1:]))
    times+=1
print(f'{times} bounded-gap and divergent-gap cluster partitions')
