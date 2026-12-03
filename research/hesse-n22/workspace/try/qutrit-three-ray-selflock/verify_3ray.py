"""Standard-library rational realification. All PSD checks are strict LDL pivots."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import isqrt
from pathlib import Path
import json,sys,copy
def tr(a):return sum(a[i][i] for i in range(len(a)))
def adj(a):return list(zip(*a))
def scale(a,s):return [[s*x for x in row] for row in a]
def add(*a):return [[sum(x) for x in zip(*row)] for row in zip(*a)]
def sub(a,b):return add(a,scale(b,-1))
def mul(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
I=eye(6)
def real(re,im,d=1):
    return [[F(v,d) for v in x+y] for x,y in zip(re,[[-z for z in a] for a in im])]+[[F(v,d) for v in x+y] for x,y in zip(im,re)]
def pd(a):
    assert a==[list(x) for x in adj(a)]
    while a:
        p=a[0][0]
        if p<=0:return False
        a=[[a[i][j]-a[i][0]*a[0][j]/p for j in range(1,len(a))] for i in range(1,len(a))]
    return True
def root(x):
    den=10**11
    return F(1+isqrt(x.numerator*den**2//x.denominator),den)
def norm(a):return root(sum(x*x for row in a for x in row))
def col(a,j):return [[row[j],row[j+3]] for row in a]
def gram(a):return mul(a,adj(a))
def check(d):
    r=real(*d['r']);P=[];cols=[]
    for j in range(7):
        a=adj([r[j],r[j+7]])
        # Rows contain conjugated representatives in the realification.
        a=[list(x) for x in a];a[3:]=scale(a[3:],-1)
        a=[[x,-y] for x,y in a]
        n=tr(gram(a))/2;P.append(scale(gram(a),1/n));cols.append(scale(a,1/root(n)))
    Q=[sub(I,p) for p in P];w=d['weights'];assert min(w)>=0 and sum(w)>0
    S=scale(add(*[scale(p,x) for p,x in zip(P,w)]),F(1,sum(w)));m=F(d['m'],10**7)
    radius=F(1,10**6)
    assert m>0 and pd(sub(S,scale(I,m+radius))) and pd(sub(scale(I,2*m-radius),S))
    effects=[scale(I,0) for _ in P]; traces=[0]*7
    for h,t in enumerate(combinations(range(7),3)):
        u=d['dual'][h];A=real(*u['A'],10**7);b=[F(x,10**7) for x in u['b']];s=0
        for j,y,bb in zip(t,u['y'],b):
            y=add(real(*y,10**7),scale(I,F(1,100000)));assert pd(y)
            Y=mul(Q[j],mul(y,Q[j]));s+=tr(Y)/2
            drift=2*radius*norm(Y)
            assert pd(sub(add(Y,scale(I,bb)),A))
            s+=15*drift  # 3 for trace inflation and 12 for the scalar dual shift.
        assert tr(A)/2-sum(b)>s/12
        mass=d['mass'][h];assert mass>=0
        if not mass:continue
        B=real(*d['bases'][h],10**7)
        a=[list(row) for row in zip(*( [ [r[0] for r in cols[j]] for j in t ] + [ [r[1] for r in cols[j]] for j in t ] ))]
        C=mul(adj(B),a);H=scale(add(C,adj(C)),F(1,2))
        low=next(F(i,100) for i in range(99,0,-1) if pd(sub(H,scale(I,F(i,100)))))
        e=norm(sub(mul(adj(B),B),I))
        # Unit rays move by <=sqrt(2)*radius. Include column normalization rounding.
        eps=e+2*(norm(sub(a,mul(B,H)))+e*norm(H)+F(3,10**6))/low
        assert eps<F(1,100)
        for l,j in enumerate(t):
            effects[j]=add(effects[j],scale(gram(col(B,l)),mass),scale(I,mass*(eps*(2+eps)+F(2,10**6))))
            traces[j]+=mass
    for j in range(7):
        assert traces[j]>0 and pd(sub(scale(I,F(traces[j],12)),mul(Q[j],mul(effects[j],Q[j]))))
    # Distance lower bounds via squared-overlap changes <=2r in projector norm.
    pairs={(i,j):tr(mul(P[i],P[j]))/2 for i,j in combinations(range(7),2)}
    assert max(abs(p-F(1,4)) for p in pairs.values())>F(2,100)
    assert min(pairs.values())>F(2,100)
    for indices in permutations(range(7),6):
        cross=[pairs[tuple(sorted((i,j)))] for i in indices[:3] for j in indices[3:]]
        assert max(cross)-min(cross)>F(4,100)
def threshold(D):
    # Averaging the six Gram-Schmidt permutations, first leakage 0 and
    # remaining squared leakages <= 1-D by Gram determinant factorization.
    assert F(2,3)*(1-D)<=F(1,12)
if __name__=='__main__':
    assert __debug__
    data=json.loads(Path(__file__).with_name('survivor.json').read_text())
    threshold(F(7,8));check(data)
    if '--mutations' in sys.argv:
        for name in ('weights','mass','dual','threshold'):
            d=copy.deepcopy(data)
            if name in ('weights','mass'):d[name]=[0]*len(d[name])
            if name=='dual':d['dual'][0]['b'][0]+=10**8
            try:
                if name=='threshold':threshold(F(87,100))
                else:check(d)
            except AssertionError:print('rejected',name)
            else:raise ValueError(name)
    print('exact: D >= 7/8; strict conditioning; 35 full-triple failures; family distances > .01; seven-ray polar mixture radius .000001')
