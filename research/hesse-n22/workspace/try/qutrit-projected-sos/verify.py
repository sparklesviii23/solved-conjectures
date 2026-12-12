"""Exact check for the nine-contact triple certificate. Only integer arithmetic."""
from pathlib import Path
import sys,json,gzip
HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE),str(HERE.parent/'qutrit-tilted-bands')]
from model import P,G,one,base,rot,back,flip,yx,xx,det,minor,SB,realpoly
assert __debug__
def norm(p):return sum(map(abs,p.values()))
# c I + sum B_ij |v_i><v_j|
class A:
    def __init__(s,c=0,B=None):
        s.c=c if isinstance(c,P) else one*c
        s.B=B or {}
    def __add__(s,t):
        b=s.B.copy()
        for ij,v in t.B.items():b[ij]=b.get(ij,P())+v
        return A(s.c+t.c,b)
    def __mul__(s,p):return A(s.c*p,{ij:v*p for ij,v in s.B.items()})
    def __sub__(s,t):return s+t*(-1)
    def tr(s):return s.c*3+sum((v*G[j,i] for (i,j),v in s.B.items()),P())
    def perm(s,r):return A(s.c.perm(r),{(r[i],r[j]):v.perm(r) for (i,j),v in s.B.items()})
    def sym(s):return s+s.perm(flip)
    def bound(s,project=False):
        # det(G) I = V adj(G) V*. Cancel powers of abc from c.
        c=P(s.c);h=P()
        abc=1+16**2+16**4
        while True:
            d=P((k-abc,v) for k,v in c.items() if all((k>>l)&15 for l in (0,8,16)))
            if not d:break
            h=h+d;c=c-d*det
        return norm(c)+sum(norm(s.B.get((i,j),P())+h*minor(j,i)) for i,j in G if not project or i*j)
I=A(1)
def outer(i,j):return A(0,{(i,j):one})
X,Y,Z=[outer(i,i) for i in base]
def w(*v):
    r=outer(v[0],v[-1])
    for i,j in zip(v,v[1:]):r=r*G[i,j]
    return r
def herm(*v):return w(*v)+w(*reversed(v))
def basis(n):
    # 12(n-1) times each ordered potential, summed over the Y,Z swap.
    u=n-2;d=12*(n-1)
    tr=[(G[0,2]*G[2,0]*u+1+xx)*d-n*(d//3),
        (G[1,2]*G[2,1]*u+1+xx)*d-n*(d//3),
        herm(0,1,2).tr()*(u*d//2)-xx*((n-6)*d//3)]
    terms=[m*l for m in [I,Y] for l in tr]
    terms.extend([(Z*u+X+Y)*d-I*(n*d//3),herm(1,2)*(u*d)-Y*(2*(n-3)*d//3),(herm(1,0,2)*u+Y*(xx*2))*d])
    for _ in range(3):
        for m in terms:yield m.sym()
        terms=[t*(2*xx-1) for t in terms]
    yield (I*(xx*d-4*(n-3))).sym()
    yield (Y*d-I*(4*n)).sym()
def normal(i,j):
    u,v=rot[i],back[i];s,t=rot[j],back[j]
    return I*minor(i,j)-outer(s,u)*G[v,t]+outer(s,v)*G[u,t]+outer(t,u)*G[v,s]-outer(t,v)*G[u,s]
def blocks(D):
    for k,gn,g,it in SB.blocks(D):
        if k not in ('nrm','vec') and (gn!='1' or k!='sca'):continue
        if k=='nrm' and gn!='1':continue
        it=[t for t in it if sum(abs(i) for i in SB.charge(t[-1]))<=2]
        if len(it)>=4:yield k,realpoly(g),it
def check_pd(rows):
    a=[row+[rows[j][i] for j in range(i+1,len(rows))] for i,row in enumerate(rows)]
    den=1
    for i,r in enumerate(a):
        p=r[i];assert p>0
        for t in a[i+1:]:
            for j in range(i+1,len(rows)):
                t[j],rem=divmod(t[j]*p-t[i]*r[j],den)
                assert rem==0
        den=p
def gram(x,D):
    total=A()
    for k,g,it in blocks(D):
        rows=[[next(x) for i in range(j+1)] for j in range(len(it))]
        check_pd(rows)
        for j,(_,a,e) in enumerate(it):
            for i,(_,b,f) in enumerate(it):
                coeff=rows[max(i,j)][min(i,j)]
                if not coeff:continue
                key=sum((e[z]+f[z^1])*16**z for z in range(6))
                t=g*P({key:coeff})
                if k=='sca':m=I
                else:
                    l,r='XYZ'.index(a),'XYZ'.index(b)
                    m=outer(l,r) if k=='vec' else normal(l,r)
                total=total+m*t
    return total
def verify(data,n):
    assert 4<=n<=9 and all(type(v) is int for v in data)
    x=iter(data)
    D=12 if n==9 else 8
    F=sum((m*next(x) for m in basis(n)),A())
    margin=next(x)
    T=gram(x,D).sym();B=gram(x,D);S=gram(x,D).sym()
    assert next(x,None) is None
    U=T+T.perm(rot)+T.perm(back)
    h9=norm(T.tr()*3-U.tr())+(U*3-I*U.tr()).bound()
    W=B.perm(yx)
    loss12=T*12-I*T.tr()+((W-B)*12+I*(B.tr()*10-W.tr())).sym()
    d=12*(n-1)
    eta_d=((loss12+(S+I*margin)*12)*(n-1)+F).bound(True)
    surplus=9*d*margin-2*d*h9-9*eta_d
    print('n',n,'margin',margin,'9h',h9,'d eta',eta_d,'9d surplus',surplus)
    assert surplus>0
    from fractions import Fraction
    return Fraction(surplus,9*d)
def read(n):
    with gzip.open(HERE/f'cert{n}.json.gz') as f:return json.load(f)
if __name__=='__main__':
    for n in range(4,10):verify(read(n),n)
