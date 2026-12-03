"""Isolated rational replay for the archived geometry and the actual polar bases."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import copy,json,sys,zipfile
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
def check(d):
    g=d['grid'];tau=(1-F(d['v_num'],1000))/3
    assert 0<tau<=F(1,12)
    planes=[];projectors=[];units=[]
    for row in d['r']:
        a,b=zip(*[[F.from_float(float.fromhex(z)) for z in pair] for pair in row])
        col=real([[v] for v in a],[[v] for v in b]);p=form(col);s=trace(p)/2
        assert s>F(1,4)
        units.append(scale(col,1/root(s)));projectors.append(scale(p,1/s));planes.append(sub(I,projectors[-1]))
    w=d['weights'];assert min(w)>=0 and sum(w)>0
    S=scale(I,0);m=F(d['floor'],g)
    for wi,p in zip(w,projectors):S=add(S,scale(p,F(wi,sum(w))))
    assert m>0 and pd(sub(S,scale(I,m))) and pd(sub(scale(I,2*m),S))
    effects=[scale(I,0) for _ in w];mass=[0]*7
    def push(j,a,e):
        assert a>0;effects[j]=add(effects[j],scale(e,a));mass[j]+=a
    def unpack(z):return scale(real(*z),F(1,g))
    def matrix(t):
        assert len(set(t))==3 and all(0<=i<7 for i in t)
        a=[list(row) for row in zip(*[col for k in (0,1) for i in t for col in [adj(units[i])[k]]])]
        assert pd(prod(adj(a),a))
        return a
    for t,w,z in d['polar']:
        a=matrix(t);b=unpack(z);c=prod(adj(b),a);h=scale(add(c,adj(c)),F(1,2))
        low=next((F(1,k) for k in (2,5,20,200,1000,10000,100000,1000000,10000000) if pd(sub(h,scale(I,F(1,k))))),None)
        assert low
        delta=norm(sub(prod(adj(b),b),I))
        eps=delta+2*(norm(sub(a,prod(b,h)))+delta*norm(h)+F(1,10**12))/low
        assert eps<F(1,1000)
        for k,j in enumerate(t):push(j,w,add(form(cols(b,k)),scale(I,eps*(2+eps))))
    for t,w,z in d['anch']:
        matrix(t);i,j,k=t;q=planes[i];p=projectors[i]
        x=prod(q,prod(unpack(z),q));x=add(x,scale(q,(1-trace(x)/2)/2))
        assert pd(add(p,x)) and pd(add(p,sub(q,x)))
        push(i,w,p);push(j,w,x);push(k,w,sub(q,x))
    assert sum(mass)>0
    for e,a,q in zip(effects,mass,planes):
        if a:assert pd(sub(scale(I,tau*a),prod(q,prod(e,q))))
    return d['v_num']
if __name__=='__main__':
    assert __debug__
    loc=Path(sys.argv[0]).resolve()
    data=json.loads(zipfile.ZipFile(loc).read('certificate.json') if loc.suffix=='.pyz' else loc.with_name('certificate.json').read_bytes())
    print('exact',data['name'],'visibility >=',F(check(data),1000))
    if '--mutations' in sys.argv:
        for label in ('polar','anchor','conditioning','visibility'):
            d=copy.deepcopy(data)
            if label=='polar':d['polar'][0][2][0][0][0]+=d['grid']
            if label=='anchor':d['anch'][0][0][1]=d['anch'][0][0][0]
            if label=='conditioning':d['floor']=0
            if label=='visibility':d['v_num']=999
            try:check(d)
            except AssertionError:print('rejected',label)
            else:raise ValueError(label)
