"""Exact finite mixture and open patch tests for qutrit SIC frame exchanges."""
from fractions import Fraction as F
import gzip,json,pkgutil
from pathlib import Path

DEN=10**9
def conj(x):return (x[0],-x[1])
def mul(x,y):return (x[0]*y[0]-3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def add(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def mat(fun):return [[fun(i,j) for j in range(3)] for i in range(3)]
def eye(a):return mat(lambda i,j:(a*int(i==j),0))
def plus(A,B):return mat(lambda i,j:add(A[i][j],B[i][j]))
def minus(A,B):return mat(lambda i,j:sub(A[i][j],B[i][j]))
def scale(A,c):return mat(lambda i,j:(A[i][j][0]*c,A[i][j][1]*c))
def tr(A):return sum(A[i][i][0] for i in range(3))
def project(y):
    A=mat(lambda i,j:mul(y[i],conj(y[j])))
    return scale(A,F(1,tr(A)))
def inner(A,B):
    return sum(mul(A[i][j],B[j][i])[0] for i in range(3) for j in range(3))
def pd(A):
    assert all(A[i][j]==conj(A[j][i]) for i in range(3) for j in range(3))
    # Positive unpivoted LDL in Q(sqrt(-3)).
    for j in range(3):
        t=A[j][j][0]
        if t<=0:return False
        for i in range(j+1,3):
            for k in range(j+1,3):
                q=mul(A[i][j],A[j][k])
                A[i][k]=sub(A[i][k],(F(q[0],t),F(q[1],t)))
    return True
def projectors():
    roots=[(1,0),(F(-1,2),F(1,2)),(F(-1,2),F(-1,2))]
    P=[]
    for i in range(3):
        for w in roots:
            z=[(0,0),(1,0),(-w[0],-w[1])]
            P.append(project(z[-i:]+z[:-i]))
    assert all(inner(x,y)==(1 if i==j else F(1,4)) for i,x in enumerate(P) for j,y in enumerate(P))
    return P

def patches(data,balls=True):
    P=projectors()
    V=F(79313,100000);out=[]
    for row in data:
        q=project(row['ray'])
        x=[inner(p,q) for p in P];xm=max(x);D=4*xm-1
        keep=[i for i,v in enumerate(x) if v<xm]
        assert keep==row['kept']
        E=[scale(P[i],4*(xm-x[i])/(3*D)) for i in keep]+[scale(q,1/D)]
        total=eye(0)
        for a in E:total=plus(total,a)
        assert total==eye(1)
        n=len(E);sim=[eye(0) for i in E];mass=0
        for ids,wt,ms in row['atoms']:
            mats=[mat(lambda i,j:tuple(M[i][j])) for M in ms]
            if len(ids)==3:
                for a in mats:a[2][2]=add(a[2][2],(wt-tr(a),0))
            last=eye(wt)
            for a in mats:last=minus(last,a)
            mats.append(last)
            pad=1
            while not all(pd(plus(a,eye(pad))) for a in mats):pad*=2
            mass+=wt+len(ids)*pad
            for i,a in zip(ids,mats):
                if len(ids)==3:assert tr(a)==wt
                sim[i]=plus(sim[i],plus(a,eye(pad)))
        coeff=F(row['nominal'],DEN)
        rate=F((row['nominal']//10000)-1,100000)
        assert V<rate<coeff
        weights=[tr(a) for a in E]
        def residual(target,lam,err):
            for i,(a,c,m) in enumerate(zip(E,weights,sim)):
                actual=scale(m,F(1,mass))
                rhs=plus(scale(a,target),eye((1-target)*c/3))
                left=minus(rhs,scale(actual,lam))
                inv=plus(scale(left,3),eye(-2*tr(left)/3))
                if not pd(minus(inv,eye(err[i]))):return False
            return True
        assert residual(rate,rate/coeff,[0]*n)
        radius=F(0)
        if n==9 and balls:
            # Distance in Hilbert--Schmidt norm between the new and central ray projectors.
            radius=F(1,1000)
            while True:
                Dl=D-4*radius
                if Dl>0 and min(xm-x[i] for i in keep)>2*radius:
                    error=[(F(8,3)+4*c)*radius/Dl for c in weights[:-1]]
                    error.append((1+4/D)*radius/Dl)
                    if residual(V,V/coeff,[(6*V-1)*e for e in error]):break
                radius/=2
        out.append((row['ray'],rate,radius))
    return out

def path_check(rows,vs=F(79313,100000)):
    certificates=patches(rows,balls=False)
    rays=projectors()
    assert len(certificates)==13
    for k,(one,two) in enumerate(zip(certificates,certificates[1:]),4):
        assert one[0]==[[k,0],[16,0],[-16,0]] and two[0]==[[k+1,0],[16,0],[-16,0]]
        lo,hi=F(k,16),F(k+1,16)
        w=min(one[1],two[1]);assert 0<vs<w;lam=vs/w
        for i in range(10):
            lead=1 if i==9 else -F(4,3)*rays[i][0][0][0]
            K=(1+6*w)*lead if lead>=0 else (1-3*w)*lead
            def bound(s):
                norm=2+s*s
                ray=project([(s,0),(1,0),(-1,0)])
                weight=norm if i==9 else F(4,3)*norm*(inner(ray,rays[0])-inner(ray,rays[i]))
                return (1-lam)*weight-lam*(s-lo)*(hi-s)*K
            # Recompute on both halves to tighten the quadratic Bernstein enclosure.
            for a,b in ((lo,(lo+hi)/2),((lo+hi)/2,hi)):
                a0,b0,c0=bound(a),bound((a+b)/2),bound(b)
                assert min(a0,2*b0-(a0+c0)/2,c0)>=0, (k,i,a0,b0,c0)
    return len(certificates)-1

def load(name):
    if __loader__ and hasattr(__loader__,'archive'):
        source=pkgutil.get_data('__main__',name)
    else:
        source=Path(__file__).with_name(name).read_bytes()
    return json.loads(gzip.decompress(source))

if __name__=='__main__':
    for ray,rate,r in patches(load('mixtures.json.gz')):
        print(ray,rate,r)
    print('Certified path intervals',path_check(load('path.json.gz')))
