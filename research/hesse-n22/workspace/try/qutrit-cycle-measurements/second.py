"""Second check of the mesh, column bounds and mixtures."""
from pathlib import Path
import math,sys,json,gzip
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'qutrit-path-measurements'))
import audit
assert __debug__
def reps(B):
    points=set()
    def insert(x):
        if min(x)<0 or max(x)>1:return
        a,b,c=x
        points.add(min((a,b,c),(b,c,a),(c,a,b),(1-a,1-c,1-b),(1-b,1-a,1-c),(1-c,1-b,1-a)))
    for p,q,r in product(B,repeat=3):
        x=(1-r+q*r)/(1+r*p*q)
        insert((x,1-p*x,1-q*(1-p*x)))
    for x in [F(0),F(1)]:
        def choices(x,sign):
            return {F(0),F(1)}|{1-k*x if sign==1 else (1-x)/k for k in B}
        for y in choices(x,1):
            if 0<=y<=1:
                for z in choices(x,-1)|choices(y,1):insert((x,y,z))
        for z in choices(x,-1):
            if 0<=z<=1:
                for y in choices(z,-1):insert((x,y,z))
    return sorted(points)
def pack(D,h):
    assert all(sum(z)==1 for z in zip(*D))
    return (1,*D[0],*D[1],*h)
@lru_cache(None)
def column(z,binary):
    if type(z)==int:
        assert -3<=z<=-1
        L=[0]*10;L[z]=-1
        return L
    k,*r=z
    assert all(type(a)==int for a in r)
    if k=='P':
        i,j,*raw=r
        a=audit.decode(tuple(raw))
        p,q=a[1:4],a[4:7]
        D=[p,q,tuple(1-u-v for u,v in zip(p,q))]
        h=[*a[-2:],0]
        if j:D=[D[t][::-1] for t in (1,0,2)];h=h[1::-1]+[0]
        for _ in range(i):
            D=[v[-1:]+v[:-1] for v in D[-1:]+D[:-1]];h=h[-1:]+h[:-1]
    elif k=='D':
        g,t,d,*nums=r
        u=[F(x,d) for x in nums]
        assert len(u)==3 and min(u)>=0 and sum(u)==1 and 0<=t<3 and 0<=g<3 and t!=g
        D=[[0,0,0] for _ in range(3)]
        h=[0,0,0]
        D[t]=u;D[g]=[1-w for w in u]
        v=[D[g][l%3] for l in range(g,g+3)]
        h[g]=audit.floorroot(v[0]*v[1]) if binary else audit.coh(2,v)
        h[t]=audit.floorroot(u[t]*u[(t+1)%3])
    else:
        assert k=='R'
        x,y,z,w=r
        a=[x,y,z]
        U=[]
        n=w*w+x*x+y*y+z*z
        for i in range(3):
            row=[F((2*(w*w+a[i]**2)-n) if i==j else 2*(a[i]*a[j]+(1 if (i-j)%3==1 else -1)*a[3-i-j]*w),n) for j in range(3)]
            U.append(row)
        assert all(sum(a*b for a,b in zip(u,v))==int(i==j) for i,u in enumerate(U) for j,v in enumerate(U))
        D=[[x*x for x in r] for r in U]
        c=audit.floorroot(F(3,4)) if binary else F('.93969262078')
        assert c*c<=F(3,4) if binary else (c>F(9,10) and 8*c**3-6*c<1)
        h=[abs(t[i]*t[(i+1)%3])*c for i,t in enumerate(U)]
    return pack(D,h)
def main(binary):
    with gzip.open('binary.gz' if binary else 'cycle.gz','rt') as fp:d=json.load(fp)
    q={F(v) for v in d['seq']}
    assert min(q)==1 and len(q)>1
    s=sorted(q|{1/v for v in q})
    pts=reps([s[i]*s[i+1] for i in range(len(s)-1)])
    assert len(pts)==len(d['cases']) and pts
    vals=[];central=0
    for x,rows in zip(pts,d['cases']):
        y=[1-x[1],1-x[2],1-x[0]]
        h=[min((a*k*k+b)/(2*k) for k in s) for a,b in zip(x,y)]
        assert all(t*t>=a*b for t,a,b in zip(h,x,y))
        if not rows:
            assert not binary and max(abs(t-F(1,2)) for t in x)<=F(2,25)
            assert all(t*2<=a+b for t,a,b in zip(h,x,y))
            central+=1;continue
        L=pack([[x[0],y[0],0],[0,x[1],y[1]],[y[2],0,x[2]]],h)
        Z=pack([[t/3]*3 for t in [a+b for a,b in zip(x,y)]],[0,0,0])
        M=[column(tuple(z) if isinstance(z,list) else z,binary) for z in rows]
        m=audit.kernel(M+[tuple(a-b for a,b in zip(Z,L)),tuple(-a for a in Z)])
        vals.append(F(m[-2],m[-1]))
    assert min(vals)>=F('.8187' if binary else '.79313')
    print('PASS','binary' if binary else 'general','total',len(pts),'central',central,'floor at 1e-10',int(min(vals)*10**10))
if __name__=="__main__":
    main(True)
    main(False)
