"""Rational verification of ququart cost tests transferred from the qutrit bound."""
import json
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
base = Path(__file__).resolve().parent
try:
    from pair_tools import plus, variable_times, int_coeff, root_check
    from star_reference import QUQUART, parameters, binverse, minors
except ImportError:
    from importlib.util import spec_from_file_location, module_from_spec
    sys.path.insert(0, str(base.parents[2]/"joint-certificates"/"qutrit-moments"))
    from check import QUQUART, parameters, binverse, minors
    spec = spec_from_file_location("pair_tools",base.parents[1]/"fixedframe"/"paircover"/"verify.py")
    pair_tools = module_from_spec(spec)
    spec.loader.exec_module(pair_tools)
    plus, variable_times, int_coeff, root_check = (getattr(pair_tools,name) for name in
                 ("plus","variable_times","int_coeff","root_check"))

one = (F(1), F(0), F(0), F(0))
xp = (F(0), F(1), F(0), F(0))
zero = (F(0),)*4

def evaluate(poly,x):
    return sum(t*x**i for i,t in enumerate(poly))

def poly4(v):
    par = parameters(QUQUART)
    a,b,c,e,f,g,L,H,J,K,_,_,_,_,kap = par
    w = c/2-e/4+f/8+3*L/8+3*kap/32
    same = F(1,3)+9*a/4+15*b/16+27*H/16
    def sample(x):
        _,_,_,diag,off,h,_ = minors(par,F(1),x,F(0),F(1),ambient=4)
        d0,ell,d2=diag
        da=(1-x)*d0+x*d2-2*x*(1-x)*off[1][0]
        return ell-(1-v)*(3*h+ell)/4, 3*h-ell-(1-v)*(9*h-ell)/4, da-ell, ell-d2
    values=[sample(x) for x in (F(0),F(1,4),F(1,2))]
    polys=[]
    for k in range(4):
        a,b,c=[row[k]/(1-x if k in (2,3) else 1) for row,x in zip(values,(F(0),F(1,4),F(1,2)))]
        C=8*(c+a-2*b)
        polys.append((a,4*(b-a)-C/4,C,F(0)))
    # minors are polynomials of degree at most three after restriction to the
    # two-ray chart. Four extra point checks certify both exact quotients.
    for x in (F(1,6),F(2,7),F(2,3),F(7,8),F(1)):
        assert all(evaluate(p,x)*(1-x if k in (2,3) else 1)==out for k,(out,p) in enumerate(zip(sample(x),polys)))
    return w,same,9*kap/8,polys

def small_tail():
    v=F(3,5);A=F(23,200); B=F(7,500)
    # t=sqrt(1-x), y<=min(t^2,vt). For t<=v, test the cubic.
    assert root_check(int_coeff((A,0,-A-F(1,2)+B,F(1,2))),F(0),v)
    assert root_check(int_coeff((A,-v*(F(1,2)-B),v/2-A,0)),v,F(1))
    r=F(1323,500)
    assert r*r>7
    S=4*r/(16*(1+r)**2)
    pair=F(8,3)*(A*(F(1,4)-S)+B/4)
    lower=F(1,5)-pair-v*F(43,100)/2
    assert lower>0
    print("Ququart polar pair and common default at 3/5 for m<=43/100, surplus >=", lower)

def row_check(v,mh,P,S,cells,table,mu,nu,w,same,gain,eta,beta,glob,strategy,ml):
    assert 0<=eta and 0<=beta and eta+beta<=1
    alpha=(1-v)/4;k=F(1,3)-alpha
    inv3=binverse(3);inv2=binverse(2)
    for i,j in cells:
        data=[table[(i+a,j+b)] for a,b in product(range(2),repeat=2)]
        vals=[]
        for a in range(4):
            x=F(a,3);p=P[i]*(1-x)+P[i+1]*x
            line=[]
            for b in range(3):
                y=F(b,2);s=S[j]*(1-y)+S[j+1]*y
                co=((1-x)*(1-y),(1-x)*y,x*(1-y),x*y)
                A,B,C,D,lam=[sum(c*d[k] for c,d in zip(co,data)) for k in range(5)]
                base=glob*(1-v/F(4,5))+(w-v)*s+3*v*same*s*p*p+gain*(beta*v*(1-mh)/4+3*eta*p*k*(s-1))
                if strategy in ('direct','cheap'):
                    base-=eta*gain*(3*p*k*(s-1)+F(1,12))
                    if strategy=='direct':
                        base+=eta*gain*4*p*k*(s-1)
                    else:
                        q=F(1,16)
                        assert not P[i]<q<P[i+1]
                        cheap=q*ml/4-max(0,q-p)*((1-3*alpha)*mh-alpha*s)
                        base+=eta*gain*(4*p*k*(s-mh)+F(4,3)*cheap)
                cross=3*(A*(1-p)+B*(F(1,4)-p)+C/4+D*(1-p*s))
                score=p*(base+cross+lam*alpha*s-nu*(s-1)-F(1,10**11))-mu*(1-16*p)
                line.append(score)
            vals.append(line)
        for ia,ib in product(range(4),range(3)):
            coef=sum(inv3[ia][a]*inv2[ib][b]*vals[a][b] for a,b in product(range(4),range(3)))
            if coef<0:
                raise ArithmeticError(f"row {i,j} {ia,ib}: {float(coef)}")

def interval_for(tests,xmax):
    l=F(0);r=xmax
    for a,b in tests:
        if b>0:
            l=max(l,-a/b)
        elif b<0:
            r=min(r,-a/b)
        elif a<0:
            return None
        if l>r:return None
    return l,r

def subtract(a,b):
    return tuple(x-y for x,y in zip(a,b))

def vertices(c1,c2,r,v,xmax,spread,e1=F(0),e2=F(0)):
    # The admissible polygon is y,z>=0, y<=c1 and 1-x, z<=c2 and
    # 1-x, and optionally y+z<= (1+r)v(41/25-x)/(8/5)+(1-r)(1-x).
    z=(F(0),F(0));q=(F(1),F(-1)); a=(c1,-e1);b=(c2,-e2)
    ymax=[a,q];zmax=[b,q]
    sums=[]
    if spread:
        sums=[((1+r)*v*F(41,40)+(1-r),-(1+r)*v*F(5,8)-(1-r))]
    candidates=set(product([z,*ymax],[z,*zmax]))
    for g in sums:
        for u in [z,*ymax]:candidates.add((u,subtract(g,u)))
        for u in [z,*zmax]:candidates.add((subtract(g,u),u))
    for y,zv in candidates:
        tests=[y,zv,*(subtract(c,y) for c in ymax),*(subtract(c,zv) for c in zmax),
               *(subtract(subtract(c,y),zv) for c in sums)]
        domain=interval_for(tests,xmax)
        if domain is not None:yield y,zv,domain

def pair_check(cells,v,ml,P,S,table,polys,gain,eta,spread,glob,eigen,omega,strategy):
    U,V,Y,X=polys
    active=sorted({(i+a,j+b) for i,j in cells for a,b in product(range(2),repeat=2)})
    alpha=(1-v)/4
    counts=0
    assert 0<=omega<=1
    for m,n in combinations_with_replacement(active,2):
        i,j=m;k,l=n
        pl,ul=P[max(0,i-1)],P[max(0,k-1)]
        sl,sh=S[max(0,j-1)],S[min(len(S)-1,j+1)]
        tl,th=S[max(0,l-1)],S[min(len(S)-1,l+1)]
        c1=1-3*alpha-alpha*tl/sh;c2=1-3*alpha-alpha*sl/th
        if min(c1,c2)<0 or pl*sl+ul*tl+(1-pl-ul)*ml>1:continue
        xmax=min(F(1),(1-4*pl)*(1-4*ul)/(16*pl*ul)) if pl and ul else F(1)
        p,s,u,t=P[i],S[j],P[k],S[l]
        a,b,c,d,la=table[m];e,g,h,jj,lb=table[n]
        stable=plus((s*u+t*p,U),(s*p+t*u,V),(-a-e-d*t-jj*s,one),(-b-g,xp))
        # Per-pivot cost inequality with w3=7/10, dropping (alpha-1/10)(1-x)s_j>=0.
        first=plus((s*u,Y),(s*p,X),(s*gain*eta*u/3-c+F(2,15)*lb*s,one),(-(F(16,15)*lb+F(4,3)*glob)*s,xp))
        second=plus((t*p,Y),(t*u,X),(t*gain*eta*p/3-h+F(2,15)*la*t,one),(-(F(16,15)*la+F(4,3)*glob)*t,xp))
        if strategy in ('direct','cheap'):
            factor=gain*eta/3 if strategy=='direct' else -gain*eta
            first=plus((1,first),(factor*s*u/3,one),(4*gain*eta*s/9,xp))
            second=plus((1,second),(factor*t*p/3,one),(4*gain*eta*t/9,xp))
        if omega:
            factor=4*(F(1,3)-alpha)*gain*eta*omega
            stable=plus((1,stable),(factor*(p*(1-t)+u*(1-s)),xp))
            first=plus((1,first),(-s*gain*eta*omega*(u/2+F(1,64))/3,one),(4*s*gain*eta*omega*u/3,xp))
            second=plus((1,second),(-t*gain*eta*omega*(p/2+F(1,64))/3,one),(4*t*gain*eta*omega*p/3,xp))
        e1 = c1**2/(c1+c2*th/sl) if eigen and c1 else F(0)
        e2 = c2**2/(c2+c1*sh/tl) if eigen and c2 else F(0)
        for point1,point2,domain in vertices(c1,c2,min(1,sl/th,tl/sh),v,xmax,spread,e1,e2):
            poly=plus((1,stable),(point1[0],first),(point1[1],variable_times(first)),
                      (point2[0],second),(point2[1],variable_times(second)))
            if not root_check(int_coeff(poly),*domain):
                raise ArithmeticError(f"pair {m,n} at {tuple(map(float,domain))}, {point1,point2}")
            counts+=1
    return counts

def verify(data):
    glob=F(data["global"]); assert glob>=0
    v,ml,mh=map(F,[data['v'],data['ml'],data['mh']])
    assert 0<v<=F(3,5) and ml<=mh<=1
    R=4/(1-v)-3
    P=list(map(F,data['P']));S=list(map(F,data['S']))
    assert P[0]==0 and P[-1]==F(1,4) and S[0]<=ml and S[-1]>=R*mh
    assert all(a<b for seq in (P,S) for a,b in zip(seq,seq[1:]))
    scale=data['scale'];eta=F(data['eta']);beta=F(data['beta'])
    table={tuple(n):tuple(F(z,scale) for z in row) for n,row in zip(data['nodes'],data['values'])}
    assert all(z[-1]>=0 for z in table.values())
    mu,nu=[F(a,scale) for a in data['moments']]
    assert mu<=0
    cells=[]
    for i,p in enumerate(P[:-1]):
        lo=(1-v)/(v*(3-4*p));hi=(1+3*v)/(1-v+4*v*p)
        if p:hi=min(hi,ml+(1-ml)/p)
        cells.extend((i,j) for j in range(len(S)-1) if S[j]<=hi and S[j+1]>=lo)
    w,same,gain,polys=poly4(v)
    strategy=data.get("strategy","previous")
    assert strategy in ("previous","direct","cheap")
    row_check(v,mh,P,S,cells,table,mu,nu,w,same,gain,eta,beta,glob,strategy,ml)
    k=pair_check(cells,v,ml,P,S,table,polys,gain,eta,data['spread'],glob,data.get('eigen',False),F(data.get('omega',0)),strategy)
    print('Exact ququart minimum-trace band',v,ml,mh,'cells',len(cells),'pair polynomials',k,flush=True)
    return v,ml,mh

if __name__=="__main__":
    small_tail()
    for file in (map(Path,sys.argv[1:]) if len(sys.argv)>1 else sorted((base/'profiles').glob('*.json'))):
        verify(json.loads(file.read_text()))
