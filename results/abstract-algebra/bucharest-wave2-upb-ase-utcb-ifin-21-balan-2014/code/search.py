# Search ordered monoids (thin monoidal categories) C, D of size <= N for a linearly distributive
# adjunction (U,V) -| (R,L) with U != V.
# Poset translation (all coherence diagrams commute automatically in a thin category):
#  (F,G): C->D linearly distributive:  F lax: Fx*Fy<=F(xy), 1<=F1;  G oplax: G(xy)<=Gx*Gy, G1<=1;
#   strengths F(xy)<=Gx*Fy, F(xy)<=Fx*Gy;  costrengths Fx*Gy<=G(xy), Gx*Fy<=G(xy).
#  adjunction in MonLinDist (unit (Id->RU, LV->Id), counit (UR->Id, Id->VL)):  U -| R and L -| V.
import itertools, sys
N=int(sys.argv[1])
def posets(n):
    res=[]
    pairs=[(i,j) for i in range(n) for j in range(n) if i!=j]
    for bits in itertools.product([0,1],repeat=len(pairs)):
        le=[[i==j for j in range(n)] for i in range(n)]
        for (i,j),b in zip(pairs,bits):
            if b: le[i][j]=True
        ok=all(not(le[i][j] and le[j][i]) for i,j in pairs)
        ok=ok and all(not(le[i][j] and le[j][k]) or le[i][k] for i in range(n) for j in range(n) for k in range(n))
        if ok: res.append(le)
    return res
def monoids(n):
    out=[]
    for le in posets(n):
        for tab in itertools.product(range(n),repeat=n*n):
            m=[tab[i*n:(i+1)*n] for i in range(n)]
            if any(m[0][x]!=x or m[x][0]!=x for x in range(n)): continue   # unit = 0
            if any(m[m[a][b]][c]!=m[a][m[b][c]] for a in range(n) for b in range(n) for c in range(n)): continue
            if any(le[a][b] and not le[m[a][c]][m[b][c]] for a in range(n) for b in range(n) for c in range(n)): continue
            if any(le[a][b] and not le[m[c][a]][m[c][b]] for a in range(n) for b in range(n) for c in range(n)): continue
            out.append((n,le,m))
    return out
Ms=[]
for n in range(1,N+1): Ms+=monoids(n)
print('ordered monoids:',len(Ms),flush=True)
def maps(A,B):
    na,lea,_=A; nb,leb,_=B
    for f in itertools.product(range(nb),repeat=na):
        if all(not lea[x][y] or leb[f[x]][f[y]] for x in range(na) for y in range(na)): yield f
def radj(U,A,B):  # R: B->A with U x <= y  iff x <= R y
    na,lea,_=A; nb,leb,_=B; R=[]
    for y in range(nb):
        cand=[x for x in range(na) if all(leb[U[z]][y]==lea[z][x] for z in range(na))]
        if not cand: return None
        R.append(cand[0])
    return R
def ladj(V,A,B):  # L: B->A with L y <= x iff y <= V x
    na,lea,_=A; nb,leb,_=B; L=[]
    for y in range(nb):
        cand=[x for x in range(na) if all(lea[x][z]==leb[y][V[z]] for z in range(na))]
        if not cand: return None
        L.append(cand[0])
    return L
def ld(F,G,A,B):
    na,lea,ma=A; nb,leb,mb=B
    for x in range(na):
        for y in range(na):
            xy=ma[x][y]
            if not leb[mb[F[x]][F[y]]][F[xy]]: return False
            if not leb[G[xy]][mb[G[x]][G[y]]]: return False
            if not leb[F[xy]][mb[G[x]][F[y]]]: return False
            if not leb[F[xy]][mb[F[x]][G[y]]]: return False
            if not leb[mb[F[x]][G[y]]][G[xy]]: return False
            if not leb[mb[G[x]][F[y]]][G[xy]]: return False
    if not leb[0][F[0]] or not leb[G[0]][0]: return False
    return True
found=0
for C in Ms:
    for D in Ms:
        Mcd=list(maps(C,D))
        for U in Mcd:
            R=radj(U,C,D)
            if R is None: continue
            for V in Mcd:
                if V==U: continue
                L=ladj(V,C,D)
                if L is None: continue
                if ld(U,V,C,D) and ld(R,L,D,C):
                    found+=1
                    if found<=5: print('FOUND',C,D,'U',U,'V',V,'R',R,'L',L,flush=True)
print('total found',found)
