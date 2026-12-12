"""Integer and rational checker for an anchor certificate."""
from pathlib import Path
import sys,gzip,json
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT.parent/'qutrit-trace-sos')]
from forms import *
from verify import check_pd
if not __debug__:raise RuntimeError('Assertions required')
def families(od,b,s,t,k):
    triple=(0,0,0);anchor=(0,0,1);asym=(0,1,2)
    mono=[(0,0)]
    def scheme(name,c,G,poly,D,types='TBSR'):
        for mode,i,j in orbits(c):
            if mode not in types:continue
            yield name,c,G,poly,D,mode,i,j
    yield from scheme('ord',triple,[(1,0,0)],mono,od)
    yield 'constant',None,None,None,None,None,None,None
    yield from scheme('fixed',anchor,[(1,1,1)],mono,b)
    yield from scheme('u',asym,[(1,1,0)],[(0,0),(0,1)],s)
    yield from scheme('uv3',asym,[(3,1,1),(-1,2,1)],mono,t)
    yield from scheme('u3',asym,[(3,1,0),(-1,2,0)],mono,t)
    yield from scheme('u2',asym,[(1,2,0)],mono,t)
    if k:
        yield from scheme('one',asym,[(1,0,0)],[(0,0),(1,0)],t,'SR')
        yield from scheme('3u',asym,[(3,0,0),(-1,1,0)],[(0,0),(0,1)],t)
    if k>=2:
        yield from scheme('both',asym,[(1,0,0)],[(0,0),(1,0),(0,1)],t)
        yield from scheme('3uv',asym,[(9,0,0),(-3,1,0),(-3,0,1),(1,1,1)],mono,t)
def parameters(data):
    a=F(data['a']);M=F(data['M']);v=F(data['v']);alpha=(1-v)/3
    d,h,od,b,s,t,k=data['dims']
    assert all(type(u) is int for u in data['dims'])
    assert 0<v<1 and 0<=a<=F(1,3) and (M==0 or 1-a<=M<=(1/alpha-2)*(1-a))
    assert d in range(1,5) and h in range(1,5)
    assert all(i in (6,8,10,12) for i in [od,b,s,t]) and k in (0,1,2)
    return a,M,v,d,h,list(families(od,b,s,t,k))
def sizes(spec):
    for name,c,g,poly,D,mode,i,j in spec:
        if name=='constant':yield 1;continue
        for k,mul,it in blocks(D,mode=='R'):yield len(poly)*len(it)
def read_matrix(x,n):
    rows=[[next(x) for h in range(k+1)] for k in range(n)]
    check_pd(rows)
    return rows
def accumulate(A0,W0,alpha,spec,x):
    R=1/alpha-2
    for name,c,g,poly,D,mode,i,j in spec:
        if name=='constant':
            W0[0,0][1][2]=W0[0,0][1][2]+I*read_matrix(x,1)[0][0]
            continue
        ratio={(a,b):F(1) if name!='ord' and b==c[2] else 1/R for a in c for b in c}
        values={}
        for k,gm,it in blocks(D,mode=='R'):
            n=len(it)
            mat=read_matrix(x,n*len(poly))
            for a,(e,f) in enumerate(poly):
                for b,(l,m) in enumerate(poly):
                    if b>a:continue
                    V=A()
                    for ia,ga in enumerate(it):
                        for ib,gb in enumerate(it):
                            r=ia+a*n;s=ib+b*n
                            h=mat[max(r,s)][min(r,s)]
                            if a!=b:h+=mat[ib+a*n][ia+b*n]
                            if h:V=V+atom(k,gm,ga,gb)*h
                    y=e+l,f+m
                    values[y]=values.get(y,A())+V
        for (u,v),Y0 in values.items():
            for mul,g1,g2 in g:
                p,q=u+g1,v+g2
                Y=Y0*mul
                if name=='ord':
                    apply(A0,c,mode,i,j,Y,ratio,alpha)
                    continue
                if p>=q:apply(W0[p,q],c,mode,i,j,Y,ratio,alpha)
                if p<=q and name!='fixed':
                    apply(W0[q,p],c,mode,swap[i],swap[j],Y.perm(swap),ratio,alpha)

def correction(pair,alpha):
    T,Y0=pair
    U=sum(T,A())
    fix=[I*(U.tr()*2-t.tr()*3)-U*3 for t in T]
    h=max(f.bound() for f in fix)
    val=[]
    for i,f in enumerate(fix):
        V=Y0[i]*9+f-I*(f.tr()*alpha)
        v=V.perm((0,1,2) if i==0 else (1,0,2) if i==1 else (1,2,0)).bound(True)
        val.append((v+(1-3*alpha)*h)/F(9))
    return val
def operators(a,M,d,h,z):
    o=normalcols(d,h,M)
    f=mixed(a,M,d,h)
    assert len(o)==len(z)==len(f)
    A0=blank();W={k:blank() for k in axes}
    for size,S,H in zip(z,o,f):
        for i in range(3):
            A0[1][i]=A0[1][i]+S[1][i]*size
            for k in axes:W[k][1][i]=W[k][1][i]+H[k][1][i]*size
    return A0,W
def check(data):
    a,M,v,d,h,spec=parameters(data);alpha=(1-v)/3;R=1/alpha-2
    z=data['z'];g=data['gram'];scale=data['scale']
    assert all(type(h) is int for h in z+g) and type(scale) is int and scale>0 and z[-1]>0
    A0,W=operators(a,M,d,h,z)
    x=iter(g);accumulate(A0,W,alpha,spec,x)
    assert next(x,None) is None
    ordinary=max(correction(A0,alpha))
    err={k:correction(V,alpha) for k,V in W.items()}
    w=1-a;m=M if M else w
    # E of weighted monomials on ordered distinct pairs. For M unknown, use the lower
    # bound (1-a) and the upper bound R*(1-a) for different positive terms.
    upper=M if M else w*R
    def sums(i,j):
        def power(k,s=False):
            if k==0:return 8*(R if s else 1)
            return 9*3**(k-1)*(upper if s else w)
        return [power(i,1)*power(j),power(i)*power(j,1),power(i)*power(j)]
    charge=F(0)
    for (i,j),es in err.items():
        charge+=sum(e*b for e,b in zip(es,sums(i,j)))*(1 if i!=j else F(1,2))
    net=63*m*z[-1]-F(81,2)*ordinary*w*w*upper-charge
    print('v',v,'anchor',a,'M',M,'ordinary',float(ordinary/scale),'mixed charge',float(charge/scale),'net',net/scale,'decimal',float(net/scale),flush=True)
    assert net>0
    return net/scale
def load(path):
    with gzip.open(path) as f:return json.load(f)
if __name__=='__main__':check(load(sys.argv[1]))
