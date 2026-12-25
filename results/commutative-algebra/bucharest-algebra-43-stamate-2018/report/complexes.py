#!/usr/bin/env python3
"""All choices of J for h=18. Compare actual degree complexes with the two cones."""
from heapq import heappop, heappush
from itertools import product

h=18
A=5*h**3+6*h**2+3*h+2
p=h*h+1
indices=list(product((0,1),repeat=3))
gs=[A+i*h*(h+1)+j*h*(h-1)+c*p for i,j,c in indices]
dist=[10**30]*A
dist[0]=0
heap=[(0,0)]
while heap:
    val,r=heappop(heap)
    if val!=dist[r]:continue
    for g in gs[1:]:
        q=(r+g)%A
        if val+g<dist[q]:
            dist[q]=val+g
            heappush(heap,(dist[q],q))
def bits(mask):return [i for i in range(8) if mask>>i&1]
rows=[(len(bits(mask)),*(sum(indices[i][j] for i in bits(mask)) for j in range(3)),sum(gs[i] for i in bits(mask))) for mask in range(256)]
def rank(faces,size):
    pivots={}
    for mask in faces:
        if rows[mask][0]!=size:continue
        col=sum(1<<(mask^(1<<i)) for i in bits(mask))
        while col:
            top=col.bit_length()
            if top not in pivots:
                pivots[top]=col
                break
            col ^= pivots[top]
    return len(pivots)
checked=0
for d,P,Q,R,gsum in rows:
    if not 0<Q<d:continue
    model={mask for mask,(s,x,y,_,__) in enumerate(rows)
           if (x<=P and s-y<=d-Q-1) or (s-x<=d-P and y<=Q-1)}
    for z in range(8,h-7):
        y=(h-1)*A+h*h*(h-1)+z*p+gsum
        actual={mask for mask,(*_,a) in enumerate(rows) if y-a>=dist[(y-a)%A]}
        assert actual==model
        assert sum(rows[s][0]==d-1 for s in actual)>rank(actual,d-1)+rank(actual,d)
        checked+=1
print('Actual complexes equal two-cone descriptions, homology nonzero over F2 in all',checked,'tests.')
