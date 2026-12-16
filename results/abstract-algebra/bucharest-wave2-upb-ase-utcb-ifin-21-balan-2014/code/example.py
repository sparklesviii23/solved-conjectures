# Replay: python3 -I code/example.py
# Explicit check of the counterexample: thin monoidal categories C={e,a}, D={e,b,z}.
# C: a*a=a, discrete order.  D: z absorbing (z*x=x*z=z), b*b=b, order b<=z (e incomparable).
# U(e)=e,U(a)=b;  V(e)=e,V(a)=z;  R(e)=e,R(b)=R(z)=a;  L=R.
C=['e','a']; D=['e','b','z']
mC=lambda x,y: 'e' if x==y=='e' else 'a'
def mD(x,y):
    if x=='e': return y
    if y=='e': return x
    if 'z' in (x,y): return 'z'
    return 'b'
leC=lambda x,y: x==y
leD=lambda x,y: x==y or (x,y)==('b','z')
U={'e':'e','a':'b'}; V={'e':'e','a':'z'}; R={'e':'e','b':'a','z':'a'}; L=dict(R)
ok=True
def chk(c,msg):
    global ok
    if not c: ok=False; print('FAIL',msg)
# ordered monoids
for le,m,S in ((leC,mC,C),(leD,mD,D)):
    for x in S:
        for y in S:
            for w in S:
                chk(m(m(x,y),w)==m(x,m(y,w)),'assoc')
                if le(x,y): chk(le(m(x,w),m(y,w)) and le(m(w,x),m(w,y)),'order compat')
# monotone
for F,A,B,leA,leB in ((U,C,D,leC,leD),(V,C,D,leC,leD),(R,D,C,leD,leC),(L,D,C,leD,leC)):
    for x in A:
        for y in A:
            if leA(x,y): chk(leB(F[x],F[y]),'monotone')
# adjunctions U -| R and L -| V
for x in C:
    for y in D:
        chk(leD(U[x],y)==leC(x,R[y]),'U-|R')
        chk(leC(L[y],x)==leD(y,V[x]),'L-|V')
# linearly distributive functor axioms (thin case)
def ld(F,G,A,mA,mB,leB,one='e'):
    for x in A:
        for y in A:
            xy=mA(x,y)
            chk(leB(mB(F[x],F[y]),F[xy]),'F lax'); chk(leB(G[xy],mB(G[x],G[y])),'G oplax')
            chk(leB(F[xy],mB(G[x],F[y])),'strength r'); chk(leB(F[xy],mB(F[x],G[y])),'strength l')
            chk(leB(mB(F[x],G[y]),G[xy]),'costrength r'); chk(leB(mB(G[x],F[y]),G[xy]),'costrength l')
    chk(leB(one,F[one]) and leB(G[one],one),'units')
ld(U,V,C,mC,mD,leD); ld(R,L,D,mD,mC,leC)
# U and V strong monoidal
for x in C:
    for y in C: chk(U[mC(x,y)]==mD(U[x],U[y]) and V[mC(x,y)]==mD(V[x],V[y]),'strong')
print('U(a) =',U['a'],' V(a) =',V['a'],' -> U and V are not isomorphic (thin, antisymmetric D)')
print('ALL CHECKS PASSED' if ok else 'FAILURES')
