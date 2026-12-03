from local import I,D,S,Q,iv,real,zero,add,sub,mul,scale,conj,adj,mm,pack,quantize,pairs,outer,matadd,cmatscale,tr,pd,combinations
rt=I(3).sqrt()
x=I(1)/rt;w=(I(2)/3).sqrt();r=(I(8)/9).sqrt()
k=4-(1-x);ll=2*k-2*w*w
q=(ll-(ll*ll-4*k*k*x*x).sqrt())/(2*k*k);v=1-3*q
g=(1-x+w/(1-2*q).sqrt())/2
T=2*(1-2*q)+2*q*g
bmin=1-T;bmax=T-1-r-g
phase=[real(1),(-I(1)/2,rt/2),(-I(1)/2,-rt/2)]
rays=[[real(1),zero,zero]]+[[real(x),scale(t,w),zero] for t in phase]
flag=[zero,zero,real(1)];rays.append(flag)
def ip(x,y):return sum_complex(mul(conj(t),s) for t,s in zip(x,y))
def sum_complex(vals):
    a=zero
    for z in vals:a=add(a,z)
    return a
# Use four equal flag phases for exact cancellation and phase-contrast directions.
phases=[real(1),(I(0),I(1)),real(-1),(I(0),I(-1))]
weight=[];rotations=[];energies=[]
gen=[]
for i in range(3):
    for j in range(i,3):
        for coeff in ([(0,1)] if i==j else [(1,0),(0,1)]):
            G=[[zero]*3 for _ in range(3)];G[i][j]=real(coeff[0])[0],I(coeff[1])
            if i!=j:G[j][i]=scale(conj(G[i][j]),-1)
            gen.append(G)
def comm(G,A):
    L=mm(G,A)
    return matadd(L,adj(L))
def hs(A,B):return sum((mul(conj(x),y)[0] for r,s in zip(A,B) for x,y in zip(r,s)),I(0))
F=outer(flag,flag)
W=[matadd(outer(t,t),cmatscale(F,g)) for t in rays[:4]]+[[[zero]*3 for _ in range(3)]]

for i,j in combinations(range(4),2):
    a=rays[i];b=[mul(t,scale(conj(ip(a,rays[j])),I(1)/x)) for t in rays[j]]
    plus=[scale(add(t,s),I(1)/(2*(1+x)).sqrt()) for t,s in zip(a,b)]
    minus=[scale(sub(t,s),I(1)/(2*(1-x)).sqrt()) for t,s in zip(a,b)]
    labels=(i,j,4)
    for ph in phases:
        f=[mul(t,ph) for t in flag]
        c=[scale(t,I(1)/I(2).sqrt()) for t in plus]
        e=[add(scale(t,(I(1)/2-q).sqrt()),scale(s,q.sqrt())) for t,s in zip(minus,f)]
        cols=[[add(t,s) for t,s in zip(c,e)],[sub(t,s) for t,s in zip(c,e)],
              [sub(scale(t,(2*q).sqrt()),scale(s,(1-2*q).sqrt())) for t,s in zip(minus,f)]]
        wc={}
        rc=[{} for _ in range(9)]
        for label,col in zip(labels,cols):
            P=[[mul(x,conj(y)) for y in col] for x in col]
            def put(column,vals):
                for j,x in enumerate(vals):
                    if (z:=quantize(x))!=0: column[9*label+j]=z
            put(wc,pack(P))
            idx=0
            for i in range(3):
                for j in range(i,3):
                    for coeff in ([(0,1)] if i==j else [(1,0),(0,1)]):
                        C=[[zero]*3 for _ in range(3)]
                        for k in range(3):
                            C[i][k]=mul(coeff,P[j][k])
                            if i!=j:C[j][k]=mul((-coeff[0],coeff[1]),P[i][k])
                        deriv=[[scale(add(C[l][k],conj(C[k][l])),I(1)/24) for k in range(3)] for l in range(3)]
                        put(rc[idx],pack(deriv))
                        idx+=1
        E=[[I(0) for _ in gen] for _ in gen]
        for j,col in zip(labels,cols):
            P=outer(col,col)
            dg=[comm(G,P) for G in gen]
            for i,G in enumerate(gen):
                for k,B0 in enumerate(dg):
                    E[i][k]-=hs(W[j],comm(G,B0))/2
        energies.append(E)
        weight.append(wc)
        rotations.extend(rc)
# Drop flag by normalization and two coordinates using score and flag trace.
N=34
M=24
def gram_cols(wscale,rscale):
    A=[[0]*N for _ in range(N)]
    sums=[sum(c.get(i+2,0) for c in weight) for i in range(N)]
    for idx,c in enumerate(weight+rotations):
        factor=wscale if idx<M else rscale
        en=[(i-2,z) for i,z in sorted(c.items()) if 2<=i<=N+1]
        for k,(i,x) in enumerate(en):
            for j,y in en[:k+1]:A[i][j]+=factor*x*y
    for i in range(N):
        for j in range(i+1):A[i][j]=M*A[i][j]-wscale*sums[i]*sums[j]
    return A
def pd(A):
    n=len(A)
    for k in range(n):
        pivot=A[k][k];assert pivot>0,(k,pivot)
        for i in range(k+1,n):
            for j in range(k+1,i+1):A[i][j]-=A[i][k]*A[j][k]//pivot
            A[i][i]-=n
gram=gram_cols(1,1)
for i in range(N):gram[i][i]-=M*S*S//10**6
pd(gram)
identity=[[real(int(i==j)) for j in range(3)] for i in range(3)]
tang=[]
for lab,ray in enumerate(rays):
    if lab<4:perp=[[conj(ray[1]),scale(conj(ray[0]),-1),zero],flag]
    else:perp=identity[:2]
    K0=outer(ray,ray)
    for j in range(5):
        diag=I(0)
        if j==4:A=K0
        else:
            y=[mul(a,real(1) if j%2==0 else (I(0),I(1))) for a in perp[j//2]]
            z=outer(y,ray);A=matadd(z,adj(z))
            diag=(I(15)/10 if j<2 else I(20)/100) if lab<4 else I(89)/1000
        dep=matadd(cmatscale(A,v),cmatscale(identity,(1-v)*tr(A)/3))
        com=mm(K0,A)
        com=[[scale(sub(com[i][k],conj(com[k][i])),I(1) if lab==4 else I(1)/2) for k in range(3)] for i in range(3)]
        sl=[com[i][i][1] for i in range(3)]+[c for i,k in pairs for c in com[i][k]]
        tang.append((lab,pack(dep),pack(A)+sl,diag))
U=10**20
Ldim=N+len(tang)
big=[[0]*Ldim for _ in range(Ldim)]
# Weights are inexpensive; rotations use the certified local score Hessian.
# Upper round the exact second-order loss metric with a coercive reserve.
def inverse(A):
    m=len(A)
    Z=[list(map(Q,r))+[Q(i==j) for j in range(m)] for i,r in enumerate(A)]
    for k in range(m):
        piv=Z[k][k];assert piv>0
        Z[k]=[v/piv for v in Z[k]]
        for l in range(m):
            if l!=k:Z[l]=[a-Z[l][k]*b for a,b in zip(Z[l],Z[k])]
    return [r[m:] for r in Z]
def rank_guard():
    r=[row[:N] for row in big[:N]]
    for i in range(N):r[i][i]-=U//10**6+40*N
    pd(r)
def exact_gram(contrast=False,offset=2):
    H=gram_cols(10000,0) if not contrast else [[M*10000*sum(c.get(i+offset,0)*c.get(j+offset,0) for c in weight) for j in range(N)] for i in range(N)]

    for i in range(N):
        for j in range(i+1):big[i][j]=H[i][j]*U//(M*S*S)
    for block,E in enumerate(energies):
        cols=rotations[9*block:9*(block+1)];Qm=[[Q(0)]*9 for _ in gen]
        for i,j in ((i,j) for i in range(9) for j in range(i+1)):
            x=(E[i][j]+E[j][i])/2
            z=x.l*10**12//D
            assert x.h*10**12<=(z+2)*D
            Qm[i][j]=Qm[j][i]=Q(z,10**12)
        for i in range(9):Qm[i][i]+=Q(1,100000)
        inv=inverse(Qm)
        ent=sorted(set(i-offset for col in cols for i in col if offset<=i<N+offset))
        vec={i:[c.get(i+offset,0) for c in cols] for i in ent}
        for ix,i in enumerate(ent):
            T0=[sum(a*b for a,b in zip(vec[i],r)) for r in inv]
            for j in ent[:ix+1]:
                b=sum(x*y for x,y in zip(T0,vec[j]))
                big[i][j]+=b*M*U*95//(100*S*S)
exact_gram()
rank_guard()
def fl(x):return x.l*U//D
for k,(lab,vals,cons,diag) in enumerate(tang):
    for j,x in enumerate(vals):
        if lab<4 and 9*lab+j>=2:big[N+k][9*lab+j-2]=fl(x)
        assert x.h*U//D-fl(x)<5
    for l in range(k+1):
        val=1000*sum((a*b for a,b in zip(cons,tang[l][2])),I(0))
        if k==l:val+=diag
        big[N+k][N+l]=fl(val)
        assert val.h*U//D-big[N+k][N+l]<5
# Lower-triangular approximation is within 5/U per coefficient.
for i in range(Ldim):big[i][i]-=40*Ldim
for k in range(Ldim):
    pivot=big[k][k]
    assert pivot>0,(k,pivot)
    for i in range(k+1,Ldim):
        for j in range(k+1,i+1):big[i][j]-=big[i][k]*big[j][k]//pivot
        big[i][i]-=Ldim
print('Quadratic simulation-cost comparison passed.')


for label in range(5):
    N=9;Ldim=13
    big=[[0]*Ldim for _ in range(Ldim)]
    exact_gram(True,9*label)
    rank_guard()
    for k,(_,vals,_,diag) in enumerate(tang[5*label:5*label+4]):
        for j,x in enumerate(vals):big[N+k][j]=fl(x)
        big[N+k][N+k]=fl(diag)
    for i in range(Ldim):big[i][i]-=40*Ldim
    pd(big)
print('All split-contrast curvature tests passed.')

for b in (bmin,bmax):
    z=v*(1+b)+q*(1+3*b+g);sf=-v*(b+g)-q*(1+3*b+g)
    assert z.l*1000>90*D and sf.l*100>14*D and v.l*100>79*D
    assert (T+2*b).l>0 and (T-1-g).l>0
    # Interior D0 has score given by the useful labels, each effect I/6.
    assert (T+2*b-4*(1+3*b+g)/6).l>D//2
assert ((1+r-I(1)/3)/2-g).l>0
print('Both flag ranks, endpoint spectral margins and retained right inverses checked.')
assert Q(89,1000)*Q(1001,1000)<Q(90,1000)
assert Q(1,5)*Q(501,1000)<Q(14,100)
assert Q(3,2)*Q(501,1000)<Q(79,100)
assert Q(1,100000)-Q(18,10**12)>Q(9,10**6)
assert Q(95,100)*2*24*10**6<2300**2*9
assert Q(2,S)**2*34*240*2300**2<Q(2,10**7)**2
assert Q(95,100)*Q(101,100)**3+Q(1,1000)<1
assert 4*4600**3+3*500*2*4600**2<10**15
assert 2*4600**2+2*500*2*4600<10**12
assert Q(1002)*(Q(2,10**7)*Q(1001,1000)+Q(10**12+1000,10**52))<Q(1,1000)
assert Q(1002)*10**12*Q(2,10**52)<Q(1,2)
assert Q(10**15*8,10**52)<Q(1,1000)
for b in (bmin,bmax):
    z=v*(1+b)+q*(1+3*b+g);sf=-v*(b+g)-q*(1+3*b+g)
    assert (v+sf-2*z).l>0
