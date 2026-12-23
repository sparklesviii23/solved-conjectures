import numpy as np, mpmath as mp
mp.mp.dps=40
rng=np.random.default_rng(0)
worst=(1e9,None)
for trial in range(300):
    N=int(rng.integers(3,6)); n=int(rng.integers(3,7))
    A=rng.normal(size=(n,N))
    dd=[np.linalg.norm(A[i]-A[j]) for i in range(n) for j in range(i+1,n)]
    d=min(dd); D=max(dd); lam=mp.mpf((N-2)**2)/4; muw=lam/(n-1)
    CV=4*(n-1)/d+(32/81)*(n-1)*(n-2)*D**2/d**3; AV=(n-1)/(float(lam)*CV); rs=min(d/4,AV/2)
    for k in range(40):
        i=int(rng.integers(n)); u=rng.normal(size=N); u/=np.linalg.norm(u)
        rho=mp.mpf(rs)*mp.mpf(max(rng.uniform()**rng.uniform(1,6),1e-7))
        y=[rho*mp.mpf(c) for c in u]
        Am=[[mp.mpf(c) for c in a] for a in A]
        x=[Am[i][k2]+y[k2] for k2 in range(N)]
        r2=[sum((x[k2]-Am[j][k2])**2 for k2 in range(N)) for j in range(n)]
        V=sum(sum((Am[a][k2]-Am[b][k2])**2 for k2 in range(N))/(r2[a]*r2[b]) for a in range(n) for b in range(a+1,n))
        rr=mp.sqrt(r2[i])
        margin=(lam/rr**2+1/(rr*(AV-rr))-muw*V)*rr**2/(rr**2/(AV*(AV-rr)))
        if margin<worst[0]: worst=(margin,(N,n,float(rr)))
print("min margin / guaranteed margin rho^2/(A(A-rho)) :",worst)
