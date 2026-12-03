"""Integer and rational certificates for adaptive planted and union measurements."""
from geometry import *
from math import floor
def ceilroot(q):
    if q<0:raise ValueError(q)
    return F(isqrt(int(q*10**30))+1,10**15)
def trace(A):return sum(A[i][i][0] for i in range(len(A)))
def decode(z):return [list(zip(a,b)) for a,b in zip(*z)]
def delta(A,B):return matrix(len(A),lambda i,j:sub(A[i][j],B[i][j]))
def summ(A,B):return matrix(len(A),lambda i,j:add(A[i][j],B[i][j]))
def scale(A,k):return [[times(z,k) for z in row] for row in A]
def basis_err(U,kind,ix,f,E,tr,ef,L,upper=False):
    d=len(U);eta=F(norm(eye_diff(mm(adj(U),U),L*L)),L*L);assert eta<F(1,1000)
    pe=3*d*eta
    if kind=='b':return pe
    if kind=='p':
        t=F(tr[ix],L*L);assert t>3*d*ef
        P=project([r[0] for r in U])
        line=F(norm(delta(scale(P,tr[ix]),scale(E[ix],L*L))),tr[ix]*L*L)+pe+3*(d+1)*ef/(t-3*d*ef)
        return pe+4*line
    assert kind=='v' and len(ix)==len(set(ix))==d
    T=list(map(list,zip(*(f[i] for i in ix))))
    G=mm(adj(U),T);H=matrix(d,lambda i,j:tuple((a+b)//(2*L) for a,b in zip(G[i][j],conj(G[j][i]))))
    for i,j in combinations(range(d),2):H[j][i]=conj(H[i][j])
    assert norm(H)<3*L;mu=L//2
    while mu:
        try:pd(H,mu);break
        except AssertionError:mu//=2
    if not mu:
        if upper:return None
        raise ValueError('singular selected polar basis')
    res=mm(U,H);e=ef+3*d*eta+F(sum(abs(a)+abs(b) for i in range(d) for j in range(d) for a,b in [sub(times(T[i][j],L),res[i][j])]),L*L)
    if e>=F(mu,L):
        if upper:return None
        raise ValueError('invertibility not certified')
    dist=d*eta+2*e*L/mu
    return (2+dist)*dist

def lower(rec,mode,geom):
    L,n,d,f,E,ef=geom;tr=[trace(A) for A in E];m=rec[mode]['mix'];v=F(rec[mode]['v'],L)
    if not m:return F(0)
    totalmass=sum(w for _,_,_,w in m);assert totalmass>0
    errs=[F(0)]*n;agg=[[0]*d**2 for _ in range(n)]
    for tag,lab,raw,w in m:
        assert w>=0 and len(lab)==d and all(0<=j<n for j in lab)
        kind=tag[0];assert kind=='p' or mode=='union'
        if kind=='b':assert len(set(lab))<=2
        U=decode(raw);err=basis_err(U,kind,tag[-1],f,E,tr,ef,L)
        for j,r in zip(lab,zip(*U)):
            agg[j]=[x+w*y for x,y in zip(agg[j],pack(project(r)))];errs[j]+=F(w,totalmass)*err
    # The inverse response map for Haar complements costs <= d^2/(d-2) in Frobenius norm.
    ratio=F(0)
    for j in range(n):
        t=F(tr[j],L**2)
        M=matrix(d,lambda i,k:sub(add(times(E[j][i][k],v/L**2),((1-v)*t/d*(i==k),0)),times(unpack(agg[j],d)[i][k],F(1,totalmass*L**2))))
        e=d*(norm(M)+errs[j]+3*ef)
        ratio=max(ratio,e*d**3/((d-2)*(t-3*d*ef)))
    return v/(1+ratio)

def coarse(geom):
    L,n,d,f,E,ef=geom;tr=[trace(A) for A in E];norms=[F(i,L*L) for i in tr]
    err=[3*(d+1)*ef/(t-3*d*ef) for t in norms]
    overlaps={}
    for i,j in combinations(range(n),2):
        z=total(mul(conj(a),b) for a,b in zip(f[i],f[j]))
        overlaps[i,j]=max(F(0),F(z[0]**2+z[1]**2,tr[i]*tr[j])-d*(err[i]+err[j]))
    x=min(max(overlaps[i,j] for i,j in combinations(s,2)) for s in combinations(range(n),d))
    return min(F(1),1-(1-ceilroot(1-x))/(d-1))

def singular(key,ix,d):
    if key in ('hesse','wh','flaghesse'):
        if key=='flaghesse' and 9 not in ix:return True
        phase=[(1,0),(0,1),(-1,-1)]
        v=(0,4,5) if key=='wh' else (0,1,-1)
        T=[[times(phase[(j//3*((i-j%3)%3))%3],v[(i-j%3)%3]) for i in range(3)] for j in ix if j!=9]
        z=(0,0)
        for p in permutations(range(3)):
            a,b=1,0
            for i,j in enumerate(p):
                c,e=T[i][j];a,b=a*c-b*e,a*e+b*c-b*e
            neg=sum(x>y for x,y in combinations(p,2))%2
            z=sub(z,(a,b)) if neg else add(z,(a,b))
        return z==(0,0)
    if key in ('tet','double','sicsic') or key.startswith('axial'):
        return sum(i<4 for i in ix)!=2
    return False

def upper(rec,mode,geom,base):
    L,n,d,f,E,ef=geom;tr=[trace(A) for A in E];aux=rec.get('aux'+mode)
    if not aux:return base
    W=[decode(x) for x in zip(*rec[mode]['W'])];assert all(A==adj(A) for A in W)
    normw=max(norm(A) for A in W)/F(L);hs=F(-10**5)
    sym=aux.get('pattern');symerr=F(0)
    if sym:
        from symmetry import patterns
        key=rec['name'];reps=patterns(key,n,d);m=9 if key in ('hesse','flaghesse') else 4;k=3 if m==9 else 2
        assert set(map(int,sym))==set(reps)
        a,b,c,s=aux['coeff']
        for j in range(n):
            P=scale(E[j],F(1,tr[j]));t=F(tr[j],L*L)
            pe=3*(d+1)*ef/(t-3*d*ef)
            if key=='sicsic':
                V=matrix(d,lambda h,l:add(times(P[h][l],a),(b*(h==l)*((h<2)==(j<4)),0)));factor=a
            elif j<m:
                V=matrix(d,lambda h,l:add(times(P[h][l],a),((b if h<k else c)*(h==l),0)));factor=a
            elif d-k==2:
                V=matrix(d,lambda h,l:sub(times(P[h][l],2*s),(s*(h==l and h>=k),0)));factor=2*s
            else:V=matrix(d,lambda h,l:(0,0));factor=0
            symerr=max(symerr,(norm(delta(V,W[j]))+abs(factor)*pe)/L)
    assert len(aux['pivots'])==n
    for i,raw in enumerate(aux['pivots']):
        if sym and i not in reps:continue
        U=decode(raw);er=basis_err(U,'p',i,f,E,tr,ef,L)
        mats=[mm(adj(U),mm(A,U)) for A in W];piv=max(B[0][0][0] for B in mats)
        C=[[row[1:] for row in B[1:]] for B in mats];den=L**3
        if sym:
            m=F(-10**5)
            for pat,(rawY,tt) in zip(reps[i],sym[str(i)],strict=True):
                Y=decode(rawY);assert Y==adj(Y) and len(tt)==d-1
                for j,x in zip(pat,tt):
                    pd(delta(scale(eye_diff(Y,-x),L*L),C[j]),0)
                m=max(m,F(trace(Y)+sum(tt),L))
        elif d==3:
            m=F(-10**5)
            for a,b in combinations(range(n),2):
                D=delta(C[a],C[b]);z=D[0][1]
                m=max(m,F(trace(C[a])+trace(C[b]),2*den)+ceilroot(F((D[0][0][0]-D[1][1][0])**2+4*(z[0]**2+z[1]**2),4*den**2)))
            m=max(m,F(max(map(trace,C)),den))
        else:
            Y=decode(aux['Y'][i]);assert Y==adj(Y)
            for A in C:pd(delta(scale(Y,L*L),A),0)
            m=F(trace(Y),L)
        hs=max(hs,F(piv,den)+m+d*d*normw*er+2*d*symerr)
    if mode=='union':
        for (a,b),raw in zip(combinations(range(n),2),aux['pairs'],strict=True):
            Z=decode(raw);assert Z==adj(Z);pd(Z,0);pd(delta(Z,delta(W[a],W[b])),0)
            hs=max(hs,F(trace(Z)+trace(W[b]),L))
        for ix,raw in zip(combinations(range(n),d),aux['pol'],strict=True):
            if raw is None:
                # Exact whitening preserves linear dependence of rational columns.
                if singular(rec['name'],ix,d):continue
                if rec['name'].startswith(('adv','minframe','random','walk','op')) and det([f[j] for j in ix])==(0,0):continue
                return base
            U=decode(raw);er=basis_err(U,'v',ix,f,E,tr,ef,L,True)
            if er is None:return base
            cols=[pack(project(r)) for r in zip(*U)]
            score=sum(max(dot(pack(A,2),g) for A in W) for g in cols)
            hs=max(hs,F(score,L**3)+d*d*normw*er)
    offset=F(sum(t*trace(A) for t,A in zip(tr,W)),d*L**3)
    slope=F(sum(dot(pack(A,2),pack(B)) for A,B in zip(W,E)),L**3)-offset;assert slope>0
    return min(base,(hs-offset+3*ef*d*sum(F(norm(A),L) for A in W))/slope)

def check(key):
    rec=json.loads(gzip.decompress(payload(key+'.gz')));assert rec['name']==key
    geom=geometry(rec);d=geom[2];base=coarse(geom);ans={}
    for mode in ('plant','union'):
        lo=max(lower(rec,mode,geom),F(1,d))
        hi=upper(rec,mode,geom,base)
        assert lo<=hi
        ans[mode]=[floor(lo*10**6),ceil(hi*10**6)]
    return ans
