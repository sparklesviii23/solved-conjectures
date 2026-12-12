"""Allow the largest-eigenvalue bound only on a weighted average over costs."""
from together import *
import together as t
rate=Q(os.getenv("CAP",".6"))
assert Q(1,2)<=rate<=1
@memo(None)
def isotropic(k,e,a,b,x):
    assert k==0
    if a<0:terms=[(2,x)]
    else:terms=[(1,x+((b,a),)),(-1,x+((b,0),(0,a)))]
    z={}
    for c,w in terms:push(z,reduced(0,e,unit(canon(-1,-1,w))),c)
    return {(3,*g[1:]):v for g,v in z.items()}

def iso(col):
    z={}
    for w,c in col.items():push(z,isotropic(*w),c)
    return z

def both(col):
    y=col.copy()
    push(y,iso(col),-1)
    return y
def ratio(col):
    assert all(w[0]==0 and w[2]<0 for w in col)
    y={(3,*w[1:]):c for w,c in col.items()}
    push(y,col,rate-1)
    return y

def multi(alpha):
    L=int(os.getenv("RAD",0))
    for k in range(L+1):
        for factor in ([(),(1,),(1,1)] if L else [()]):
            y={}
            for j in range(3):
                e=list(pad(factor));e[j]+=1
                for l in range(L-k+1):
                    q=(-1)**l*int(__import__('math').comb(L-k,l))
                    m=canon(-1,-1,[(0,1),(1,0)]*(k+l))
                    push(y,operation('S',j,0,m,e,alpha),q*(1 if j<2 else N-2))
            yield ('ratio',k,factor),1,[ratio(y)]
def extra(d,a,b,c,alpha):
    for key,n,cols in base(d,a,b,c,alpha):
        if len(key)>1 and key[1]=='S':
            yield key,n,[both(x) for x in cols]
            yield ('iso',*key),n,[iso(x) for x in cols]
        else:yield key,n,cols
    yield from multi(alpha)
base=t.blocks
if __name__=="__main__":
    t.blocks=extra
    go(*map(int,sys.argv[1:5]))
