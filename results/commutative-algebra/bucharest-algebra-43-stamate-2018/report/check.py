#!/usr/bin/env python3
"""Exhaustive numerical semigroup checks independent of the structural proof."""
from heapq import heappop, heappush
from itertools import product

def test(h):
    L=h-1
    m=h+1
    n=h-1
    p=h*h+1
    b=3*h*h+1
    f=2*h**3-3*h**2-1
    A=3*h*b-2*f
    F=(3*h+1)*A+f
    W=sorted({A+i*h*m+j*h*n+z*p for i,j,z in product((0,1),repeat=3)})
    assert len(W)==8 and W[-1]<2*W[0]
    dist=[F+2*A]*A
    dist[0]=0
    heap=[(0,0)]
    while heap:
        val,r=heappop(heap)
        if val!=dist[r]:continue
        for g in W[1:]:
            q=(r+g)%A
            if val+g<dist[q]:
                dist[q]=val+g
                heappush(heap,(dist[q],q))
    assert max(dist)==F+A
    genus=sum(x//A for x in dist)
    assert 2*genus-F==2*h+1
    PF={x-A for x in dist if all(x-A+g >= dist[(x+g)%A] for g in W)}
    U={L*A+h*(m-1)*n+z*p for z in range(h)}
    assert PF=={F}|U|{F-u for u in U}
    print('h=%2d, min=%7d, F=%11d, g=%11d, type=%3d, generators=%s' %
           (h,A,F,genus,len(PF),W))

for h in range(4,38,2):test(h)
