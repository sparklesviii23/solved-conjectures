"""Check Lemma A (S>0), the witness G* bound cos psi >= cos(G-G*), and swept angle = tau."""
import cmath, math, random, sys
from sim import rand_convex, interior_angles, develop
rng = random.Random(int(sys.argv[2])); N=int(sys.argv[1])
minS=1e9; maxdev=0; bad=0
for t in range(N):
    Q = rand_convex(rng.randint(3,25), rng)
    s = 10**rng.uniform(-2,0); Q=[complex(z.real, z.imag*s) for z in Q]
    m=len(Q); qs=interior_angles(Q); eps=[math.pi-q for q in qs]
    th=[rng.uniform(q+1e-6, 2*math.pi-q-1e-6) for q in qs]
    tau_c=[math.pi-x for x in th]  # tau at corner j
    # G_k heading of Q side k (k=0..m-1), side k from Q[k] to Q[k+1]; turn at corner k+1
    G=[0.0]; H=[0.0]
    for k in range(1,m+1):
        G.append(G[-1]+eps[k%m]); H.append(H[-1]+tau_c[k%m])
    tau=H[m]; beta=tau/2
    L=[abs(Q[(k+1)%m]-Q[k]) for k in range(m)]
    S=sum(L[k]*math.cos(H[k]-beta) for k in range(m))
    # find zero G* of piecewise-linear psi
    psi=[h-beta for h in H]; Gs=None
    for k in range(m):
        a,b=psi[k],psi[k+1]
        if a==0: Gs=G[k]; break
        if a*b<0: Gs=G[k]+(G[k+1]-G[k])*a/(a-b); break
    if Gs is None: Gs=G[m]
    assert abs(beta)-1e-9<=Gs<=2*math.pi-abs(beta)+1e-9
    for k in range(m):
        if math.cos(psi[k]) < math.cos(G[k]-Gs)-1e-12: bad+=1
    minS=min(minS,S/sum(L))
    # swept angle
    pts,heads,tt=develop(Q,th)
    if abs(tau)>1e-6:
        a0=pts[-1]/(1-cmath.exp(1j*tau))
        Phi=sum(cmath.phase((pts[k+1]-a0)/(pts[k]-a0)) for k in range(m))
        maxdev=max(maxdev,abs(Phi-tau))
print('trials',N,'min S/perimeter',minS,'pointwise violations',bad,'max |Phi-tau|',maxdev)
