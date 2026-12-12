"""Exact projected Gram inequality, using the earlier integer Gram engine."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'qutrit-projected-sos'))
from verify import A,gram,basis,norm,I,Y,xx,rot,back,yx,blocks
from fractions import Fraction as F
import json,gzip
def check(data,D,v):
    assert all(type(u) is int for u in data) and D in (8,9,10,11,12) and 0<v<1
    x=iter(data)
    L=sum((m*next(x) for m in list(basis(9))[:27]),A())
    h=1
    for _ in range(4):
        for m in (I,Y):L=L+(m*(h*(96*next(x)))).sym()
        h=h*(2*xx-1)
    margin=next(x)
    T=gram(x,D).sym();B=gram(x,D);S=gram(x,D).sym()
    assert next(x,None) is None
    U=T+T.perm(rot)+T.perm(back)
    h9=norm(T.tr()*3-U.tr())+(U*3-I*U.tr()).bound()
    W=B.perm(yx)
    alpha=(1-v)/3
    d=alpha.denominator;a=alpha.numerator
    loss=T*d-I*(T.tr()*a)+((W-B)*d+I*(B.tr()*(d-2*a)-W.tr()*a)).sym()
    eta=F(((loss+(S+I*margin)*d)*96+L*d).bound(True),96*d)
    error=F(2*h9,9)+eta
    return list(map(F,data[:35]))+[margin-error]
def load(path):
    with gzip.open(path) as f:data=json.load(f)
    v=F(data['v']);T=check(data['x'],data['D'],v)
    return v,[t/data['scale'] for t in T]
