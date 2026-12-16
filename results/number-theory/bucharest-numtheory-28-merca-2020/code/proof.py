# Computer-assisted proof for NUMTHEORY-28 (see notes.md). Exact rational arithmetic only.
exec(open('poly.py').read())
import sys
B=Fr(11,15)
e=lambda i: add(mul(const(2),i,i),mul(add(mul(const(4),K),const(1)),i))   # e_i = 2i^2+(4k+1)i
def Mi(n,i):   # 30 M = D L + (2L-4D^2) i - 12 D i^2 - 8 i^3, D=2k+1, L=2n+8-2k
    D=add(mul(const(2),K),const(1)); L=add(mul(const(2),n),const(8),mul(const(-2),K))
    return sc(Fr(1,30),add(mul(D,L),mul(sub(mul(const(2),L),mul(const(4),D,D)),i),mul(const(-12),D,i,i),mul(const(-8),i,i,i)))
def Mpi(n,i):
    D=add(mul(const(2),K),const(1)); L=add(mul(const(2),n),const(8),mul(const(-2),K))
    return sc(Fr(1,30),add(mul(const(2),L),mul(const(-4),D,D),mul(const(-24),D,i),mul(const(-24),i,i)))
def Ai(n,i): return add(sc(Fr(1,2),Mi(n,i)),sc(Fr(-1,4),Mpi(n,i)),const(Fr(-48,30)/48))
n=add(e(I),X)                       # n = e_I + x
A0=Ai(n,const(0)); AI=Ai(n,I); MI=Mi(n,I)
# sanity: A0 == k(n+k+6)/15 and A(i)+A(i+1)==M(i)
assert sub(A0,sc(Fr(1,15),mul(K,add(n,K,const(6)))))=={}
ii=P({(0,0,1):Fr(1)})  # reuse x as a free symbol for the identity check with n free: check numerically instead
for (k,i,x) in [(1,3,5),(2,7,1),(5,2,9)]:
    nn=2*i*i+(4*k+1)*i+x
    for j in range(0,6):
        a=lambda jj: ev(Ai(const(nn),const(jj)),k,0,0)
        assert a(j)+a(j+1)==ev(Mi(const(nn),const(j)),k,0,0)
Vc=lambda par: add(A0,sc(-(-1)**par,AI),sc((-1)**par,sc(Fr(1,30),mul(add(X,const(1)),add(X,const(8))))))  # clipped, x<=2I+2k-1
Vu=lambda par: add(A0,sc(-(-1)**par,AI),sc((-1)**par,MI))                                               # unclipped, 2I+2k<=x<=4I+4k+2
lin_even_c=add(A0,neg(AI))     # I even, clipped: drop the nonnegative (x+1)(x+8)/30
err=sc(B,add(I,const(1)))
cases=[]
xa=add(mul(const(2),I),mul(const(2),K)); xb=add(mul(const(4),I),mul(const(4),K),const(2)); xc=sub(xa,const(1))
for par in (0,1):
    if par==0: cases.append(('even clipped (lower bound, linear)',par,lin_even_c,[const(0),xc]))
    else:      cases.append(('odd clipped (concave)',par,Vc(1),[const(0),xc]))
    cases.append(('unclipped (linear)',par,Vu(par),[xa,xb]))
def nonneg_coeffs(p): return all(c>=0 for c in p.values()) and p.get((0,0,0),0)>0
regions=[('k>=3,I>=1',3,1),('k=2,I>=3',2,3),('k=1,I>=21',1,21)]
allok=True
for name,par,Vp,ends in cases:
    for xe in ends:
        G=sub(subs(Vp,2,xe),err)          # polynomial in k,I
        for rname,k0,i0 in regions:
            fixk=(rname.startswith('k=2') or rname.startswith('k=1'))
            # I = i0' + 2b with parity par: choose smallest I>=i0 with I%2==par
            i1=i0 if i0%2==par else i0+1
            Ib=add(const(i1),mul(const(2),I))       # I -> i1+2b (b>=0), reusing symbol I for b
            if fixk: Kb=const(k0)
            else: Kb=add(const(k0),K)               # k -> k0+a
            H=subs(subs(G,1,Ib),0,Kb)
            ok=nonneg_coeffs(H)
            if name.startswith('even clipped'): ok_even_drop=ok   # superseded by tangent pass below
            else: allok&=ok
            print(f'{name:38s} par={par} x={"lo" if xe is ends[0] else "hi"} {rname:12s} coeffs>=0 & const>0: {ok}')
print('(even clipped rows above use a cruder bound; certified below by tangents)')

# ---- refinement for I even, clipped region (convex in x): piecewise tangent lower bounds ----
def deriv_x(p): return P({(m[0],m[1],m[2]-1):c*m[2] for m,c in p.items() if m[2]>0})
V0=Vc(0); dV0=deriv_x(V0)
def tangent_ok(Pn):
    ok=True
    for j in range(Pn):
        a=sc(Fr(j,Pn),xc); b=sc(Fr(j+1,Pn),xc); m=sc(Fr(2*j+1,2*Pn),xc)
        Vm=subs(V0,2,m); dVm=subs(dV0,2,m)
        for xe in (a,b):
            T=add(Vm,mul(dVm,sub(xe,m)))
            G=sub(T,err)
            for rname,k0,i0 in regions:
                fixk=rname.startswith('k=2') or rname.startswith('k=1')
                i1=i0 if i0%2==0 else i0+1
                H=subs(subs(G,1,add(const(i1),mul(const(2),I))),0,const(k0) if fixk else add(const(k0),K))
                if not nonneg_coeffs(H): ok=False
    return ok
for Pn in (1,2,4,8,16):
    r=tangent_ok(Pn); print('even clipped, tangent pieces',Pn,'certified:',r)
    if r: break
allok&=r
print('ALL ANALYTIC REGIONS CERTIFIED' if allok else 'NOT CERTIFIED')

# ---- finite part: (k,I) outside the regions: I=0 (trivial), k=2 & I<=2, k=1 & I<=20 ; plus a direct check of the conjecture ----
N=3000
def series_inv(a,parts):
    a=a[:]
    for m in parts:
        for i in range(m,N+1): a[i]+=a[i-m]
    return a
def Fk(k):
    a=[0]*(N+1); i=0
    while 2*i*i+(4*k+1)*i<=N:
        s=1 if i%2==0 else -1; ee=2*i*i+(4*k+1)*i
        a[ee]+=s
        if ee+2*i+2*k+1<=N: a[ee+2*i+2*k+1]-=s
        i+=1
    return a
fin=True
for k,Imax in ((1,20),(2,2)):
    h=series_inv(Fk(k),[1,3,5]); top=2*(Imax+1)**2+(4*k+1)*(Imax+1)
    assert top<=N
    neg=[t for t in range(top) if h[t]<0]; fin&=not neg
    print('finite check k=%d, n<e_%d=%d: negatives'%(k,Imax+1,top),neg)
# direct check of Conjecture 4 as printed, k<=10, n<=N
T=lambda m:m*(m+1)//2
for k in range(1,11):
    th=[0]*(N+1); m=0
    while T(m+2*k)<=N:
        th[T(m+2*k)]+= -1 if T(m)%2 else 1; m+=1
    lhs=series_inv(th,range(1,N+1,2))
    rhs=[0]*(N+1); hk=series_inv(Fk(k),[1,3,5])
    for t in range(N+1-T(2*k)): rhs[t+T(2*k)]=hk[t]
    rhs=series_inv(rhs,range(7,N+1,2))
    fin&=(lhs==rhs) and min(lhs)>=0
    print('k',k,'Conj4 series == q^{T_2k} H_k / prod_{m odd>=7}(1-q^m):',lhs==rhs,' min coeff:',min(lhs))
print('PROOF COMPLETE' if allok and fin else 'PROOF INCOMPLETE')
