# Replay: python3 -I adj.py
# Agore-Militaru categories E1,E2,E3 of normalized crossed systems (H,G,alpha,f) for small abelian
# H=Z_a, G=Z_b with trivial action (alpha trivial; f a normalized 2-cocycle G x G -> H).
# Crossed product H #_f G = H x G with (h,g)(h',g') = (h+h'+f(g,g'), g+g').
# E1: psi with psi i = i', pi' psi = pi.  E2: triples (eta,psi,gamma), psi i = i' eta, pi' psi = gamma pi.
# E3: all group homs psi.  Functors F12(psi)=(id,psi,id), F23(eta,psi,gamma)=psi, i = F23 F12.
# Adjoint test: F: A->B has a right adjoint iff for every Y in B some (Z,u in B(FZ,Y)) makes
# A(X,Z) -> B(FX,Y), phi |-> u o F(phi) bijective for all X; dually for left adjoints.
import itertools, sys
def run(a,b):
    H=range(a); G=range(b)
    # normalized cocycles (trivial action): f(0,g)=f(g,0)=0, f(x,y)+f(x+y,z)=f(y,z)+f(x,y+z)
    cocs=[]
    keys=[(x,y) for x in G for y in G if x and y]
    for vals in itertools.product(H,repeat=len(keys)):
        f={(x,y):0 for x in G for y in G}; f.update(dict(zip(keys,vals)))
        if all((f[(x,y)]+f[((x+y)%b,z)]-f[(y,z)]-f[(x,(y+z)%b)])%a==0 for x in G for y in G for z in G):
            cocs.append(f)
    objs=list(range(len(cocs)))
    els=[(h,g) for h in H for g in G]
    def mul(f,p,q): return ((p[0]+q[0]+f[(p[1],q[1])])%a,(p[1]+q[1])%b)
    def homs(i,j):
        out=[]
        for img in itertools.product(els,repeat=len(els)):
            psi=dict(zip(els,img))
            if all(psi[mul(cocs[i],p,q)]==mul(cocs[j],psi[p],psi[q]) for p in els for q in els): out.append(tuple(psi[e] for e in els))
        return out
    idx={e:k for k,e in enumerate(els)}
    E3={(i,j):homs(i,j) for i in objs for j in objs}
    def endo(n): return [tuple((m*x)%n for x in range(n)) for m in range(n)]
    E2={}; E1={}
    for i in objs:
        for j in objs:
            E2[(i,j)]=[]; E1[(i,j)]=[]
            for psi in E3[(i,j)]:
                P=lambda e: psi[idx[e]]
                for eta in endo(a):
                    for gam in endo(b):
                        if all(P((h,0))==(eta[h],0) for h in H) and all(P(e)[1]==gam[e[1]] for e in els):
                            E2[(i,j)].append((eta,psi,gam))
                            if eta==tuple(range(a)) and gam==tuple(range(b)): E1[(i,j)].append(psi)
    comp3=lambda u,v: tuple(u[idx[v[k]]] for k in range(len(els)))   # u o v
    def test(name,A,B,Fmap):
        # A,B: dict of hom-lists; Fmap: morphism of A -> morphism of B (objects identical)
        right=all(any(all(len({comp3(u,Fmap(phi)) for phi in A[(X,Z)]})==len(A[(X,Z)]) and
                          {comp3(u,Fmap(phi)) for phi in A[(X,Z)]}==set(B[(X,Y)]) for X in objs)
                      for Z in objs for u in B[(Z,Y)]) for Y in objs)
        left=all(any(all(len({comp3(Fmap(phi),u) for phi in A[(Z,X)]})==len(A[(Z,X)]) and
                         {comp3(Fmap(phi),u) for phi in A[(Z,X)]}==set(B[(Y,X)]) for X in objs)
                     for Z in objs for u in B[(Y,Z)]) for Y in objs)
        print(f'  {name}: right adjoint={right}, left adjoint={left}')
    print(f'H=Z{a}, G=Z{b}: {len(objs)} crossed systems; |E1|,|E2|,|E3| hom counts',
          sum(len(v) for v in E1.values()),sum(len(v) for v in E2.values()),sum(len(v) for v in E3.values()))
    E2psi={k:[t[1] for t in v] for k,v in E2.items()}
    # F12 lands in E2: compare via the psi-component is not enough (E2 morphisms are triples), so test with triples
    def test2(name,A,B,Fmap,compB):
        right=all(any(all(sorted(map(str,[compB(u,Fmap(phi)) for phi in A[(X,Z)]]))==sorted(map(str,B[(X,Y)])) and
                          len({str(compB(u,Fmap(phi))) for phi in A[(X,Z)]})==len(A[(X,Z)]) for X in objs)
                      for Z in objs for u in B[(Z,Y)]) for Y in objs)
        left=all(any(all(sorted(map(str,[compB(Fmap(phi),u) for phi in A[(Z,X)]]))==sorted(map(str,B[(Y,X)])) and
                         len({str(compB(Fmap(phi),u)) for phi in A[(Z,X)]})==len(A[(Z,X)]) for X in objs)
                     for Z in objs for u in B[(Y,Z)]) for Y in objs)
        print(f'  {name}: right adjoint={right}, left adjoint={left}')
    comp2=lambda u,v: (tuple(u[0][x] for x in v[0]), comp3(u[1],v[1]), tuple(u[2][x] for x in v[2]))
    idA=tuple(range(a)); idG=tuple(range(b))
    test2('F12: E1->E2',E1,E2,lambda psi:(idA,psi,idG),comp2)
    test('F23: E2->E3',E2,E3,lambda t:t[1])
    test('i: E1->E3',E1,E3,lambda psi:psi)
for a,b in [(1,2),(2,1),(2,2),(2,3)]:   # H in {1, Z2}: Aut(H) trivial, so every weak action is trivial
    run(a,b)
