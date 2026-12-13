"""Disjoint interiors, with both boundary conventions certified."""
from itertools import product
from fractions import Fraction as F
def factor(index):
    return {'outer':F(0),'low':F(9,80),'mixed':F(3,20),'high':F(1,5)}[index]
def bands():
    return ('outer','low','mixed','high')
def grid(index):
    h=4096
    if index=='outer':
        for s,i,j,k,l in product((-1,1),range(8),range(8),range(8),range(8)):
            if i<=j and i<7:
                yield s,(i*h,j*h,2*k*h,2*l*h,(i+1)*h,(j+1)*h,2*(k+1)*h,2*(l+1)*h)
        return
    edges=[i*h for i in range(8)]+[57*512,8*h]
    assert edges[-3:]==[28672,29184,32768]
    for s,i,j,k,l in product((-1,1),range(9),range(9),range(8),range(8)):
        if i>j:continue
        region='outer' if i<7 else 'low' if j==7 else 'high' if i==8 else 'mixed'
        if index==region:
            yield s,(edges[i],edges[j],2*k*h,2*l*h,edges[i+1],edges[j+1],2*(k+1)*h,2*(l+1)*h)
