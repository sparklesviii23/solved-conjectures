"""Exact ratio certificate for the 3/4 qutrit contact problem."""
from fractions import Fraction as F
import gzip,json,sys
from math import comb,lcm
from pathlib import Path
assert __debug__
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'qutrit-projected-sos'))
from verify import A,I,X,Y,Z,P,G,one,xx,herm,gram,blocks,rot,back,yx,norm,check_pd,SB,realpoly

def scalar_blocks(D):
    for k,gn,g,it in SB.blocks(D):
        if k=='sca' and sum(map(abs,SB.charge(it[0][-1])))<=2:
            yield realpoly(g),it

def scalar(x,D):
    ret=P()
    for g,it in scalar_blocks(D):
        rows=[[next(x) for _ in range(k+1)] for k in range(len(it))]
        check_pd(rows)
        for i,(_,_,e) in enumerate(it):
            for j,(_,_,f) in enumerate(it):
                z=rows[max(i,j)][min(i,j)]
                if z:
                    assert sum(e)+sum(f)<=D-1
                    ret=ret+g*P({sum((e[k]+f[k^1])*16**k for k in range(6)):z})
    return I*ret

def ordered(t):
    # Six times the polynomial for a single order after compression at X.
    assert len(t)==35
    h=[G[0,2]*G[2,0]*6-2,G[1,2]*G[2,1]*6-2,herm(0,1,2).tr()*3-xx*2]
    base=[m*a for m in (I,Y) for a in h]
    base.extend([Z*6-I*2,herm(1,2)*3-Y*2,herm(1,0,2)*3])
    r=2*xx-1
    val=A()
    for i in range(3,-1,-1):
        val=val*r+(I*t[27+2*i]+Y*t[28+2*i])*6
        if i<3:val=val+sum((m*a for m,a in zip(base,t[9*i:9*i+9])),A())
    return val

def gram_check(D,t,c,R):
    assert D in (8,10,12) and R>=1 and all(type(a) is int for a in t+c)
    x=iter(c)
    T=gram(x,D).sym();B=gram(x,D);S=gram(x,D).sym();Z0=scalar(x,D)
    assert next(x,None) is None
    U=T+T.perm(rot)+T.perm(back)
    fix=I*(U.tr()*2-T.tr()*3)-U*3
    h9=fix.bound()
    W=B.perm(yx)
    loss=T*12-I*T.tr()+((W-B)*12+I*(B.tr()*10-W.tr())).sym()
    r,s=R.numerator,R.denominator
    ratio=(Z0*r-Z0.perm(yx)*s).sym()
    op=(loss+S*12+ordered(t).sym()*2)*r+ratio*12
    corrected=op*9+(fix*12-I*fix.tr())*r
    eta=F(corrected.bound(True),108*r)
    e1=F(h9,12)+eta
    e2=F(op.bound(True),12*r)+F(2*h9,9)
    return min(e1,e2),h9,eta

def directed(t,p,q,x,y):
    # Value per unit trace. Form by substituting the sum over distinct thirds.
    u=(p+q)/3;r=2*x-1
    H=[u-p-q*x,u-p*x-q,-2*u*x]
    J=H+[a*y for a in H]+[u-q*y,(u-q)*y,-q*x*y]
    a=sum(J[k]*(t[k]+r*(t[k+9]+r*t[k+18])) for k in range(9))
    b=sum(r**j*(t[27+2*j]+y*t[28+2*j]) for j in range(4))
    return a+(1-p-q)*b

def power(vals):
    # Monomial coefficients from values at 0,1,...,d.
    out=[F(0)]*len(vals)
    poly=[F(1)]
    for i in range(len(vals)):
        for j,c in enumerate(poly):out[j]+=c*vals[0]
        vals=[b-a for a,b in zip(vals,vals[1:])]
        poly=[(a-i*b)/(i+1) for a,b in zip([F(0)]+poly,poly+[F(0)])]
    return out

def bern(poly,a,b):
    # Bernstein coefficients on [a,b] with a common positive integer scaling.
    d=len(poly)-1
    q=lcm(a.denominator,b.denominator)
    u,v=int(q*a),int(q*(b-a))
    den=lcm(*(x.denominator for x in poly))
    f=[int(c*den)*q**(d-i) for i,c in enumerate(poly)]
    t=[sum(comb(i,j)*f[i]*u**(i-j) for i in range(j,d+1))*v**j for j in range(d+1)]
    M=lcm(*(comb(d,j) for j in range(d+1)))
    return [sum(t[j]*comb(i,j)*(M//comb(d,j)) for j in range(i+1)) for i in range(d+1)]

def positive(co,depth=16):
    if min(co)>=0:return 1
    assert co[0]>=0 and co[-1]>=0 and depth>0,(co,depth)
    a=[];b=[];n=len(co)
    for k in range(n):
        a.append(co[0]<<(n-1-k));b.append(co[-1]<<(n-1-k))
        co=[u+v for u,v in zip(co,co[1:])]
    return positive(a,depth-1)+positive(b[::-1],depth-1)

def table(N,R,t,abc,mu,delta):
    assert N>0 and mu<=0 and delta>0 and len(abc)==(N+1)*2
    assert all(len(v)==3 and all(type(w) is int for w in v) for v in abc)
    # Row inequality also checked at p=0 before removal of the factor p.
    pc=0
    for b in (0,N+1):
        for i in range(N):
            v=abc[b+i];w=abc[b+i+1]
            def sample(u):
                p=F(i+u,3*N)
                A,B,C=[a+u*(h-a) for a,h in zip(v,w)]
                return p*(3*A*(1-p)+B*(1-3*p)+C-delta)-mu*(1-9*p)
            pc+=positive(bern(power([sample(k) for k in range(4)]),F(0),F(1)))
    c=(10-1/R)/12
    j=(10*R-1)/12
    d=c*c/(c+j)
    h=(1-c)/(1-d)
    assert 0<h<1
    nodes=[(F(i,3*N),s,max(0,i-1)) for s in (F(1),R) for i in range(N+1)]
    # Precompute the two directions of the edge in monomial form. Degree at most four after substitution.
    ec=0
    for i,(p,s,l) in enumerate(nodes):
        for j in range(i,len(nodes)):
            q,w,k=nodes[j]
            mx=min(F(1),F((N-l)*(N-k),l*k)) if l*k else F(1)
            f=abc[i];g=abc[j]
            for a,b,y0,y1 in [(F(0),min(mx,h),c,-d),(h,mx,F(1),F(-1))]:
                if a>b:continue
                V=[];Y0=[];Y1=[]
                for x in range(5):
                    y=y0+y1*x
                    z=s*directed(t,p,q,x,0)
                    r=w*directed(t,q,p,x,0)
                    V.append(z+r-f[0]-g[0]-x*(f[1]+g[1]))
                    Y0.append(s*directed(t,p,q,x,y)-z-f[2]*y)
                    Y1.append(w*directed(t,q,p,x,y)-r-g[2]*y)
                for u,v in [(0,0),(1,0),(0,1),(1,1)]:
                    f0=power([r+u*y+v*z for r,y,z in zip(V,Y0,Y1)])
                    ec+=positive(bern(f0,a,b))
    return pc,ec

def check(data,needed=None,verbose=True):
    R=F(data['R'])
    assert R>=1 and (needed is None or R>=needed)
    D=data['D'];N=data['N'];t=data['t'];c=data['gram'];abc=data['abc']
    delta=data['delta'];mu=data['mu'];scale=data['scale']
    assert all(type(u) is int for u in [D,N,delta,mu,scale]) and scale>0
    e,h9,eta=gram_check(D,t,c,R)
    net=delta-F(28,27)*R*e
    if verbose:
        print('trace ratio',R,'degree',D,'grid',N,'integers',len(c))
        print('9h',h9,'eta',eta,'scale',scale,'net',net,'normalized',float(net/scale),flush=True)
    assert net>0
    n,m=table(N,R,t,abc,mu,delta)
    if verbose:print('verified row pieces',n,'pair pieces',m,'PASS',flush=True)
    return net/scale

def load(path):
    with gzip.open(path,'rt') as f:return json.load(f)
if __name__=='__main__':check(load(ROOT/(sys.argv[1] if len(sys.argv)>1 else 'r16.gz')))
