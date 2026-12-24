# Exact real crossing q*(n) = sup{q real : beta^q_k >= 0 for all k in the binding window}.
# beta^{Q-eps}_k = sum_j C(eps+j-1,j) beta^Q_{k-j}  (multiplication by (1-t)^(-eps), positive coefficients),
# so feasibility is monotone in real q and hdepth = floor(q*). beta^Q_i are exact integers (exact.py sums).
# Usage: realcross.py MOD n [A]   MOD in I,J,SI,SJ ; window k in kap* n +- A sqrt(n) ; prints q*(n).
import sys, math
import numpy as np
from math import comb
C0={'I':0.7842408178217176086,'J':0.7842408178217176086,'SI':0.4381986761017090639,'SJ':0.4381986761017090639}
C1={'I':-0.94130650202227,'J':-1.09593429011290,'SI':-0.63649498391647,'SJ':-0.99485445565711}
KAP={'I':0.2395542041624,'J':0.2395542041624,'SI':0.1647308492635,'SJ':0.1647308492635}
JT={'I':160,'J':160,'SI':520,'SJ':520}          # convolution truncation (main-term ratio 0.53 resp. 0.85 per step)
def gam_range(m,Q,ks):
    # gamma(m, Q+1-k, k) for k in ks, by the single sum with exact ratio updates
    out={}
    for k in ks:
        if k<0: out[k]=0; continue
        b=Q+1-k; tot=0; s=0; cb=1; cm=comb(m,k)
        while True:
            tot+= cm*cb if s%2==0 else -cm*cb
            if 2*s+2>k or s+1>m: break
            # C(b+s,s+1) and C(m-s-1,k-2s-2)
            cb=cb*(b+s)//(s+1)
            num=cm*(k-2*s)*(k-2*s-1); den=(m-s)*(m-k+s+1) if (m-k+s+1)!=0 else 0
            if den==0: cm=comb(m-s-1,k-2*s-2)
            else: cm=num//den
            s+=1
        out[k]=tot
    return out
def betas(mod,n,Q,ks):
    m=n-Q; g1=gam_range(m,Q,ks)
    if mod in ('J','SJ'):
        g2={k:gam_b(m-2,Q+1-k,k-2) for k in ks}   # gamma(m-2,b,k-2), same b
        qv={k:g1[k]-g2[k] for k in ks}
    else: qv=g1
    if mod in ('I','J'): return {k:comb(m+k-1,k)-qv[k] for k in ks}
    return qv
def gam_b(m,b,k):
    if k<0: return 0
    tot=0; s=0; cb=1; cm=comb(m,k)
    while True:
        tot+= cm*cb if s%2==0 else -cm*cb
        if 2*s+2>k or s+1>m: break
        cb=cb*(b+s)//(s+1)
        den=(m-s)*(m-k+s+1)
        cm = comb(m-s-1,k-2*s-2) if den==0 else cm*(k-2*s)*(k-2*s-1)//den
        s+=1
    return tot
def kernel(eps,J):
    c=np.empty(J+1); c[0]=1.0
    for j in range(1,J+1): c[j]=c[j-1]*(eps+j-1)/j
    return c
def crossing(mod,n,A=4.0):
    J=JT[mod]; kc=KAP[mod]*n; w=A*math.sqrt(n)
    klo=max(2,int(kc-w)); khi=int(kc+w)
    Q=math.floor(C0[mod]*n+C1[mod])+1
    for attempt in range(6):
        ks=list(range(max(0,klo-J),khi+1))
        B=betas(mod,n,Q,ks)
        # normalised vectors v_k[j] = beta_{k-j} / scale_k
        V=[];
        for k in range(klo,khi+1):
            sc=max(abs(B[k-j]) for j in range(0,min(J,k-0)+1) if k-j in B) or 1
            e=sc.bit_length()-60
            V.append([ (B[k-j]>>e if e>0 else B[k-j]<<(-e)) / 2.0**60 if k-j in B else 0.0 for j in range(J+1)])
        V=np.array(V)
        f=lambda eps: (V@kernel(eps,J)).min()
        if f(0.0)>=0: Q+=1; continue
        if f(1.0)<0: Q-=1; continue
        lo,hi=0.0,1.0           # f(lo)<0 infeasible, f(hi)>=0 feasible; feasibility monotone in eps
        for _ in range(45):
            mid=(lo+hi)/2
            if f(mid)>=0: hi=mid
            else: lo=mid
        kbind=klo+int(np.argmin(V@kernel(lo,J)))
        return Q-hi, kbind, klo, khi
    raise RuntimeError('no bracket')
if __name__=='__main__':
    mod=sys.argv[1]; A=float(sys.argv[3]) if len(sys.argv)>3 else 4.0
    for n in map(int,sys.argv[2].split(',')):
        q,kb,klo,khi=crossing(mod,n,A)
        x=C0[mod]*n+C1[mod]
        print(mod,n,'q*=%.6f'%q,'q*-(c0 n+c1)=%+.5f'%(q-x),'binding k=%d (k/n=%.4f, window %d..%d)'%(kb,kb/n,klo,khi),flush=True)
