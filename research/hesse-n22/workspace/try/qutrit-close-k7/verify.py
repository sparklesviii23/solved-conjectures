"""Isolated rational replay for the archived geometry and the actual polar bases."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import copy,json,sys,zipfile
from itertools import combinations, permutations
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
I=eye(6)
def adj(a):return list(zip(*a))
def scale(a,f):return [[x*f for x in row] for row in a]
def add(a,b):return [[x+y for x,y in zip(i,j)] for i,j in zip(a,b)]
def sub(a,b):return add(a,scale(b,-1))
def prod(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def trace(a):return sum(row[i] for i,row in enumerate(a))
def root(x):
    d=10**14
    return F(1+isqrt(x.numerator*d*d//x.denominator),d)
def norm(a):return root(sum(x*x for row in a for x in row))
def real(a,b):return [list(x)+[-y for y in z] for x,z in zip(a,b)]+[list(z)+list(x) for x,z in zip(a,b)]
def cols(a,j):return [[row[j],row[j+3]] for row in a]
def form(a):return prod(a,adj(a))
def pd(a):
    assert a==[list(x) for x in adj(a)]
    while a:
        p=a[0][0]
        if p<=0:return False
        a=[[a[i][j]-a[i][0]*a[0][j]/p for j in range(1,len(a))] for i in range(1,len(a))]
    return True
def ctr(a):return trace(a)/2
def sandwich(p,a):return prod(p,prod(a,p))
def check(d):
    scale0=d['scale']
    def unpack(z):return scale(real(*z),F(1,scale0))
    def sum_m(ms):
        ans=scale(I,0)
        for m in ms:ans=add(ans,m)
        return ans
    w=d['w'];assert w==[18,18,10,13,13,0,0]
    P=[];Q=[];units=[];cost=[]
    for i,(a,b,c) in enumerate(d['points']):
        assert a*a+b*b==c*c and c>0
        amp=F(1,2) if i>=5 else F(1)
        v=[F(1),0,0];u=[F(0)]*3;j=1 if i in (0,1,5) else 2
        v[j]=amp*F(a,c);u[j]=amp*F(b,c)
        z=real([[x] for x in v],[[x] for x in u]);M=form(z);n=ctr(M)
        p=scale(M,1/n);q=sub(I,p);P.append(p);Q.append(q);units.append(scale(z,1/root(n)))
        y=sandwich(q,unpack(d['cost'][i]));assert pd(add(y,p));cost.append(y)
    assert d['points'][:5]==[[1,0,1],[-1,0,1],[1,0,1],[-5,12,13],[-5,-12,13]]
    assert all(p[0][0]==F(1,2) for p in P[:5]) and all(p[0][0]>F(1,2) for p in P[5:])
    S=scale(sum_m([scale(p,a) for p,a in zip(P,w)]),F(1,sum(w)))
    assert S==[[F((2 if i%3==0 else 1)*(i==j),4) for j in range(6)] for i in range(6)]
    s=list(map(ctr,cost))
    for i,j in permutations(range(7),2):
        assert pd(sub(scale(I,(10*s[i]-s[j])/12-F(1,200000)),sub(cost[i],cost[j])))
    loss=allow=weighted_trace=F(0)
    for k,t in enumerate(combinations(range(7),3)):
        i,j,l=t;pr=w[i]*w[j]*w[l]
        if not pr:continue
        D=1-sum(ctr(prod(P[a],P[b])) for a,b in combinations(t,2))+2*ctr(prod(P[i],prod(P[j],P[l])))
        assert D>=0
        if not D:continue
        st=sum(s[j] for j in t);mass=pr*D*st
        A=[list(row) for row in zip(*[adj(units[i])[u] for u in (0,1) for i in t])]
        B=unpack(d['bases'][str(k)]);H=prod(adj(B),A);H=scale(add(H,adj(H)),F(1,2))
        low=F(1,100);assert pd(sub(H,scale(I,low)))
        delta=norm(sub(prod(adj(B),B),I))
        eps=delta+2*(norm(sub(A,prod(B,H)))+delta*norm(H)+F(1,10**12))/low
        assert eps<F(1,100000)
        pol=sum(ctr(prod(form(cols(B,a)),cost[j])) for a,j in enumerate(t))-eps*(2+eps)*st
        anc=0
        for a in t:
            b,c=[z for z in t if z!=a]
            H=sandwich(Q[a],sub(cost[b],cost[c]))
            rad=2*ctr(prod(H,H))-ctr(H)**2
            anc+=ctr(prod(Q[a],cost[c]))+(ctr(H)-root(rad))/2
        loss+=mass*(pol+anc/3)/2;allow+=mass*st/12;weighted_trace+=mass*st
    assert weighted_trace>0 and loss>allow
    assert 1-3*loss/weighted_trace<F(747,1000)
    print('exact: unique conditioning weights, kappa*=2; all 42 repeats < -1/200000 in stored cost units; Rule C visibility < 747/1000')
if __name__=='__main__':
    assert __debug__
    loc=Path(sys.argv[0]).resolve()
    data=json.loads(zipfile.ZipFile(loc).read('counterexample.json') if loc.suffix=='.pyz' else loc.with_name('counterexample.json').read_bytes())
    check(data)
    if '--mutations' in sys.argv:
        for label in ('weights','cost','polar','geometry'):
            d=copy.deepcopy(data)
            if label=='weights':d['w'][5]=1
            if label=='cost':d['cost'][0]=[[[0]*3 for _ in range(3)] for _ in range(2)]
            if label=='polar':next(iter(d['bases'].values()))[0][0][0]+=d['scale']
            if label=='geometry':d['points'][3][0]+=1
            try:check(d)
            except AssertionError:print('rejected',label)
            else:raise ValueError(label)
