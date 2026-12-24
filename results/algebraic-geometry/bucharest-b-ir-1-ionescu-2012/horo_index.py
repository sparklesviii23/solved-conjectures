# Index of Pasquier's smooth horospherical varieties of Picard number 1 from h0(O(t)) = sum_{a+b=t} dim V(a w + b w')
# (Weyl dimension formula; Serre symmetry chi(t) = (-1)^n chi(-i-t)). Run: python3 -I horo_index.py
from fractions import Fraction as Fr
from itertools import product
def ip(u,v): return sum(Fr(a)*Fr(b) for a,b in zip(u,v))
def weyl(pos,rho,lam):
    num=Fr(1); den=Fr(1)
    for al in pos:
        c=2/ip(al,al)
        num*=c*ip([l+r for l,r in zip(lam,rho)],al); den*=c*ip(rho,al)
    return num/den
def Bsys(m):
    E=lambda i:[Fr(int(k==i)) for k in range(m)]
    pos=[]
    for i in range(m):
        pos.append(E(i))
        for j in range(i+1,m):
            pos.append([a-b for a,b in zip(E(i),E(j))]); pos.append([a+b for a,b in zip(E(i),E(j))])
    om=[[Fr(1) if k<=j else Fr(0) for k in range(m)] for j in range(m-1)]+[[Fr(1,2)]*m]
    return pos,om
def F4():
    E=lambda i:[Fr(int(k==i)) for k in range(4)]
    pos=[E(i) for i in range(4)]
    for i in range(4):
        for j in range(i+1,4):
            pos.append([a-b for a,b in zip(E(i),E(j))]); pos.append([a+b for a,b in zip(E(i),E(j))])
    for s in product([1,-1],repeat=3):
        pos.append([Fr(1,2)]+[Fr(x,2) for x in s])
    h=Fr(1,2)
    om=[[1,1,0,0],[2,1,1,0],[Fr(3,2),h,h,h],[1,0,0,0]]
    return pos,[[Fr(x) for x in w] for w in om]
def rho_of(pos): return [sum(a[k] for a in pos)/2 for k in range(len(pos[0]))]
def study(name,pos,w1,w2,n):
    rho=rho_of(pos)
    h=[sum(weyl(pos,rho,[a*x+(t-a)*y for x,y in zip(w1,w2)]) for a in range(t+1)) for t in range(n+6)]
    def P(t):
        s=Fr(0)
        for a in range(n+1):
            term=h[a]
            for b in range(n+1):
                if b!=a: term*=Fr(t-b,a-b)
            s+=term
        return s
    assert all(P(t)==h[t] for t in range(n+1,n+6))
    idx=[i for i in range(1,n+2) if all(P(t)==(-1)**n*P(-i-t) for t in range(-n-3,n+3))]
    print(f"{name}: n={n} h0(O(1))={h[1]} index={idx} -> if LQEL then delta=2i-n={[2*i-n for i in idx]}")
pos,om=Bsys(3); print("check B3 dims V(w1),V(w3):",weyl(pos,rho_of(pos),om[0]),weyl(pos,rho_of(pos),om[2]))
study("(B3,w1,w3)",pos,om[0],om[2],9)
for m in (3,4,5):
    pos,om=Bsys(m)
    n=m*(m+3)//2  # dim of (B_m, w_{m-1}, w_m) horospherical variety: dim G/(P_{m-1} cap P_m)+1
    study(f"(B{m},w{m-1},w{m})",pos,om[m-2],om[m-1],n)
pos,om=F4(); print("check F4 dims V(w4),V(w1):",weyl(pos,rho_of(pos),om[3]),weyl(pos,rho_of(pos),om[0]))
study("(F4,w2,w3)",pos,om[1],om[2],23)
