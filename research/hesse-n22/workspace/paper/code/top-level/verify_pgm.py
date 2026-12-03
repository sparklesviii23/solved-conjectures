"""Standalone exact checks for the unit-trace selector. See PGM-door.md."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import prod
from verify_mixed import load, dot, cross, eye
from verify_directional import Interval as I
from master_dual import mul, conj, add

if not __debug__:
    raise RuntimeError("Enable assertions")

def pos3(B):
    return B[0][0]>0 and B[0][0]*B[1][1]>B[0][1]**2 and dot(B[0],cross(B[1],B[2]))>0

def fixed_frames():
    for data,cert in zip(load('pgm_diagnostics.json'),load('pgm_frame_certificates.json'),strict=True):
        frame=[list(map(F,r['frame'])) for r in data['rows']]
        n=len(frame); assert cert['n']==n
        identity=eye();c=[dot(f,f) for f in frame]
        assert all(v>0 for v in c)
        assert all(sum(f[i]*f[j] for f in frame)==identity[i][j] for i in range(3) for j in range(3))
        marg=[[[F(0) for _ in range(3)] for _ in range(3)] for _ in frame];mass=0
        for S in combinations(range(n),3):
            p=dot(frame[S[0]],cross(frame[S[1]],frame[S[2]]))**2
            if not p:continue
            mass+=p;effects=[]
            for packed in cert['X'].get(','.join(map(str,S)),[]):
                a,b,x,y,z=[F(t,10**9) for t in packed]
                effects.append([[a,x,y],[x,b,z],[y,z,1-a-b]])
            if effects:
                effects.append([[identity[i][j]-sum(B[i][j] for B in effects) for j in range(3)] for i in range(3)])
            else:
                effects=[[[v/3 for v in row] for row in identity]]*3
            for label,B in zip(S,effects,strict=True):
                assert sum(B[k][k] for k in range(3))==1 and pos3(B)
                for i in range(3):
                    for j in range(3):marg[label][i][j]+=p*B[i][j]
        assert mass==1
        h=F(cert['target'],10000)
        for i,(f,B,row) in enumerate(zip(frame,marg,data['rows'])):
            assert sum(B[j][j] for j in range(3))==c[i]
            perp=next(v for e in identity if any(v:=cross(f,e)))
            V=[perp,cross(f,perp)]
            def form(x,y):return dot(x,[dot(r,y) for r in B])
            sl=[[c[i]*(1-h)/3*dot(u,v)-form(u,v) for v in V] for u in V]
            assert sl[0][0]>0 and sl[0][0]*sl[1][1]>sl[0][1]**2
            # The exported rational adversary is the projection of this seed.
            seed=[[F(row['seed'][j][k],10**7)+F(j==k,10**6) for k in range(3)] for j in range(3)]
            sl=[[dot(u,[dot(r,v) for r in seed]) for v in V] for u in V]
            assert sl[0][0]>0 and sl[0][0]*sl[1][1]>sl[0][1]**2
        assert h>F(84,100)
        r=I((1-h)/3).sqrt()+F(1,100)
        assert (1-4*r*r).lo>F(76,100)
        print(n,'labels: all qutrit contact costs pass at',h)

# Arithmetic over Q(omega), omega^2+omega+1=0.
def esc(x,z):return (x*z[0],x*z[1])
def esum(terms):
    out=(0,0)
    for z in terms:out=add(out,z)
    return out
def lin(*args):
    return [[esum(esc(k,B[i][j]) for k,B in args) for j in range(3)] for i in range(3)]
def pair(B,C):return esum(mul(B[i][j],C[j][i]) for i in range(3) for j in range(3))
def det(B):
    out=[]
    for p in permutations(range(len(B))):
        z=(1,0)
        for i,j in enumerate(p):z=mul(z,B[i][j])
        out.append(esc((-1)**sum(p[i]>p[j] for i,j in combinations(range(len(B)),2)),z))
    return esum(out)
def epd(B):
    assert all(B[i][j]==conj(B[j][i]) for i in range(3) for j in range(3))
    for k in range(1,4):
        a,b=det([r[:k] for r in B[:k]])
        assert a>0 and b==0

def orbit(f,k,filename,lower,upper):
    omega=[(1,0),(0,1),(-1,-1)]
    unit=[[(int(i==j),0) for j in range(3)] for i in range(3)]
    P=[];Q=[];R=[];den=sum(x*x for x in f)
    for a in range(3):
        for b in range(3):
            ray=[esc(f[(i-a)%3],omega[i*b%3]) for i in range(3)]
            P.append([[esc(F(1,den),mul(x,conj(y))) for y in ray] for x in ray])
            Q.append([[(int(i==j==a),0) for j in range(3)] for i in range(3)])
            R.append(lin((1,unit),(-1,P[-1]),(-1,Q[-1])))
    A=[lin((k,q),(1-k,r)) for q,r in zip(Q,R)]
    def rep(S):return min(tuple(sorted(3*((i//3+a)%3)+(i%3+b)%3 for i in S)) for a in range(3) for b in range(3))
    masses={}
    for S in combinations(range(9),3):
        norm,im=det(lin(*[(1,P[i]) for i in S]));assert im==0 and norm>=0
        if norm:masses[rep(S)]=masses.get(rep(S),0)+norm/27
    assert sum(masses.values())==1
    def unpack(entries,unittrace=False):
        B=lin((0,unit))
        for (i,j),(a,b) in zip(combinations_with_diag(),entries,strict=True):
            z=F(a+b,10**9),F(2*b,10**9)
            B[i][j]=z;B[j][i]=conj(z)
        if unittrace:B[2][2]=add((1,0),esc(-1,add(B[0][0],B[1][1])))
        return B
    costs=[F(0),F(0)];dual=F(0)
    for row in load(filename):
        S=tuple(row['S']);p=masses.pop(S)
        X=[unpack(m,True) for m in row['X']]
        X.append(lin((1,unit),(-1,X[0]),(-1,X[1])))
        Y=unpack(row['Y']);t=[F(z,10**9) for z in row['t']]
        for j,i in enumerate(S):
            epd(X[j]);epd(lin((1,A[i]),(-1,Y),(-t[j],unit)))
            for b,B in enumerate((Q,R)):
                a,im=pair(B[i],X[j]);assert im==0;costs[b]+=p*a
        dual+=p*(pair(Y,unit)[0]+sum(t))
    assert not masses
    assert 1-max(costs)>lower and 1-dual<upper
    for i,j in combinations(range(9),2):
        for a,b in [(i,j),(j,i)]:epd(lin((1,A[a]),(-1,A[b]),(upper,unit)))
    print('Complex orbit',f,'fixed-frame SDP plus binary minimax in',lower,upper)

def combinations_with_diag():
    return [(i,j) for i in range(3) for j in range(i,3)]

def six_rays():
    alpha=F(4,5);beta=F(1,8);hi=(1+alpha)/2;lo=(1-alpha)/2
    a=1/I(2).sqrt();b=I(2/(1+3*beta)).sqrt()
    distinct=3*(hi*2*(a-b)*(a-b)/9+lo*beta*b*b)
    duplicate=lo*(2*beta/(1+beta)+F(1,2))
    gain=1-(distinct+3*duplicate)/4
    assert F('.8948')<gain.lo<=gain.hi<F('.8950')
    blind=1-hi*(F(1,12)+F(3,8)*(1-1/I(2).sqrt()))
    assert blind.hi<F('.83')
    rays=[];costs=[]
    for i in range(3):
        for sign in (1,-1):
            x=[0]*3;x[(i+1)%3]=1;x[(i+2)%3]=sign;r=x.copy();r[(i+2)%3]*=-1
            rays.append(x)
            costs.append([[hi*(i==j==k)+lo*r[j]*r[k]/2 for k in range(3)] for j in range(3)])
    mass=[F(0)]*4
    for S in combinations(range(6),3):
        mass[len({i//2 for i in S})]+=F(dot(rays[S[0]],cross(rays[S[1]],rays[S[2]]))**2,64)
    assert mass[2:]==[F(3,4),F(1,4)]
    for i in range(6):
        for j in range(6):
            B=[[costs[i][a][b]-costs[j][a][b]+F(86,100)*(a==b) for b in range(3)] for a in range(3)]
            assert pos3(B)
    print('Six-label mixed PGM beats .8948; binary below .86 and fixed polar below .83.')

def phased_sic():
    # Quotient ring Q[c]/(8 c^3-6c-1); c=cos(pi/9).
    def plus(a,b):return tuple(x+y for x,y in zip(a,b))
    def scale(z,p):return tuple(z*x for x in p)
    def times(p,q):
        coeff=[F(0)]*5
        for i,x in enumerate(p):
            for j,y in enumerate(q):coeff[i+j]+=x*y
        for i in (4,3):
            coeff[i-3]+=coeff[i]/8;coeff[i-2]+=3*coeff[i]/4
        return tuple(coeff[:3])
    one=(1,0,0);c=(0,1,0)
    T=[one,c]
    for _ in range(8):T.append(plus(scale(2,times(c,T[-1])),scale(-1,T[-2])))
    A,B,D=[plus(one,scale(2,T[i])) for i in (2,4,8)]
    end=plus(A,plus(scale(2,times(B,c)),scale(8,times(D,times(c,T[2])))))
    assert end==(0,0,0)
    l,r=F('.93969262078590'),F('.93969262078592')
    assert 8*l**3-6*l-1<0<8*r**3-6*r-1
    x=I(l,r)
    def ev(p):return p[0]+x*(p[1]+x*p[2])
    assert ev(D).hi<0 and (2*ev(B)+8*ev(D)*(6*x*x-1)).hi<0
    G0=(3-ev(A)-(ev(D)+ev(B))/2)/27
    Gend=(3-ev(times(A,c))-(ev(times(D,T[4]))+ev(times(B,T[2])))/2)/27
    t3=(1+4*x)/6
    worst=t3-3*(G0-Gend)
    assert F('.78723580')<worst.lo<=worst.hi<F('.78723582')
    print('Phased SIC family, fixed polar average sharp all-cost floor in (.78723580,.78723582).')

def scaling():
    from pgm_balance import balanced_weights
    assert balanced_weights([[0,1,0],[0,0,0],[0,0,0]]) is None
    # A nonreversible circulation with prescribed weights (2,3,1).
    target=[2,3,1]
    flow=[[0,4,1],[1,0,4],[4,1,0]]
    b=[[F(flow[i][j]*target[j],target[i]) for j in range(3)] for i in range(3)]
    weights=balanced_weights(b)
    assert all(w.lo<=x<=w.hi and w.hi-w.lo<F(1,10**16) for w,x in zip(weights,target))
    w=balanced_weights([[0,3,0],[12,0,0],[0,0,0]])[1]
    assert w.lo<=F(1,2)<=w.hi
    # Classical trace repair on commuting effects. Entries are row diagonals.
    rows=[[F(7,8),F(1,2),F(0)],[F(1,8),F(1,2),F(1,4)],[F(0),F(0),F(3,4)]]
    sums=list(map(sum,rows))
    kept=[[v/max(1,t) for v in r] for t,r in zip(sums,rows)]
    leftover=[1-sum(r[j] for r in kept) for j in range(3)]
    deficit=[max(F(0),1-t) for t in sums]
    repaired=[[v+d*g/sum(deficit) for v,g in zip(r,leftover)] for r,d in zip(kept,deficit)]
    assert all(sum(r)==1 and min(r)>=0 for r in repaired)
    assert all(sum(r[j] for r in repaired)==1 for j in range(3))

def ququart():
    rec=load('pgm_ququart.json')
    frame=[list(map(F,row)) for row in rec['frame']]
    n=len(frame);unit=[[F(i==j) for j in range(4)] for i in range(4)]
    assert all(sum(f[i]*f[j] for f in frame)==unit[i][j] for i in range(4) for j in range(4))
    templates={tuple(S):data for S,data in rec['bases']}
    # Floor each contribution on a common grid and add a spectral error budget.
    grid=10**18
    marginal=[[[0]*4 for _ in range(4)] for _ in frame];terms=[0]*n
    ps=[(p,(-1)**sum(p[i]>p[j] for i,j in combinations(range(4),2))) for p in permutations(range(4))]
    total=0
    for S in combinations(range(n),4):
        mass=sum(sign*prod(frame[j][k] for j,k in zip(S,p)) for p,sign in ps)**2
        if not mass:continue
        total+=mass;models=templates.pop(S,[[1,[]]])
        W=sum(w for w,_ in models)
        for w,rr in models:
            assert w>0
            cols=unit
            for a in rr:
                cols=[[v-2*dot(a,b)*t/dot(a,a) for v,t in zip(b,a)] for b in cols]
            assert [[dot(u,v) for u in cols] for v in cols]==unit
            for label,b in zip(S,cols):
                terms[label]+=1
                for i in range(4):
                    for j in range(4):
                        marginal[label][i][j]+=mass*w/W*b[i]*b[j]*grid//1
    assert not templates and total==1
    h=F(rec['target'],10000)
    for row,B,count in zip(frame,marginal,terms):
        norm=dot(row,row);V=[]
        pivot=next(i for i,x in enumerate(row) if x)
        for i in range(4):
            if i==pivot:continue
            u=[F(0)]*4;u[i]=row[pivot];u[pivot]=-row[i];V.append(u)
        bound=(1-h)*norm/4-F(4*count,grid)
        slack=[[bound*dot(u,v)-F(dot(u,[dot(r,v) for r in B]),grid) for v in V] for u in V]
        assert pos3(slack)
    # Connectivity of the nonorthogonality graph excludes a block decomposition.
    seen={0}
    for _ in frame:seen|={j for j,f in enumerate(frame) if any(dot(f,frame[i]) for i in seen)}
    assert len(seen)==n and h>F(82,100)
    print('Irreducible eight-label ququart, physical ONB mixture for every contact cost:',h)

def verify():
    scaling();six_rays();fixed_frames();phased_sic();ququart()
    for row in load('pgm_contact_examples.json')['orbit_adversaries']:
        orbit(row['fiducial_numerator'],F(row['weight_missing_axis']),row['certificate'],
              *map(F,row['fixed_frame_interval']))
    h=I(F(2,3)).sqrt()
    threshold=(1+h)/(4-2*h)
    assert F('.76742346141747')<threshold.lo<=threshold.hi<F('.76742346141748')
if __name__=='__main__':verify()
