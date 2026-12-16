# Exact check (integers) of the example for ALGEBRA-28. Replay: python3 -I verify.py
# A = k[x,y]/(x^2,y^2), basis 1,x,y,xy; E = x d/dx - y d/dy; [f,g] = f E(g) - g E(f).
import itertools
from fractions import Fraction
n=4; MON=[(0,0),(1,0),(0,1),(1,1)]; idx={m:i for i,m in enumerate(MON)}
def mul(u,v):
    r=[0]*n
    for i,ci in enumerate(u):
        for j,cj in enumerate(v):
            if ci and cj:
                m=(MON[i][0]+MON[j][0],MON[i][1]+MON[j][1])
                if m in idx: r[idx[m]]+=ci*cj
    return r
def E(u): return [c*(MON[i][0]-MON[i][1]) for i,c in enumerate(u)]   # E(x^i y^j) = (i-j) x^i y^j
def add(*vs): return [sum(t) for t in zip(*vs)]
def sc(s,u): return [s*c for c in u]
def br(u,v): return add(mul(u,E(v)),sc(-1,mul(v,E(u))))
e=[[int(i==j) for j in range(n)] for i in range(n)]; one=e[0]; Z=[0]*n
# E is a derivation of A: E(uv) = uE(v)+E(u)v on the basis (also E(x^2)=2x^2, E(y^2)=-2y^2 lie in the ideal)
for a,b in itertools.product(e,repeat=2): assert E(mul(a,b))==add(mul(a,E(b)),mul(E(a),b))
for a,b,c in itertools.product(e,repeat=3):
    assert add(br(a,b),br(b,a))==Z
    assert add(br(br(a,b),c),br(br(b,c),a),br(br(c,a),b))==Z
    assert br(mul(a,b),c)==add(mul(a,br(b,c)),mul(br(a,c),b),sc(-1,mul(mul(a,b),br(one,c))))
def det(M):
    M=[[Fraction(x) for x in r] for r in M]; d=Fraction(1); m=len(M)
    for c in range(m):
        p=next((r for r in range(c,m) if M[r][c]),None)
        if p is None: return 0
        if p!=c: M[c],M[p]=M[p],M[c]; d=-d
        d*=M[c][c]
        for r in range(c+1,m):
            f=M[r][c]/M[c][c]; M[r]=[x-f*y for x,y in zip(M[r],M[c])]
    return d
G=[[mul(e[i],e[j])[3] for j in range(n)] for i in range(n)]; assert det(G)!=0      # nu = coeff of xy: associative Frobenius
B=[[0,0,0,1],[0,0,-2,0],[0,-2,0,0],[1,0,0,0]]
bf=lambda u,v: sum(u[i]*B[i][j]*v[j] for i in range(n) for j in range(n))
for a,b,c in itertools.product(e,repeat=3): assert bf(br(a,b),c)==bf(a,br(b,c))
assert det(B)!=0                                                                    # Lie Frobenius
# integrals nu: rows nu([a,b]c) - nu(a[b,c]) = 0; rank 3 with nu_x = nu_y = nu_xy = 0 forced
rows=[add(mul(br(a,b),c),sc(-1,mul(a,br(b,c)))) for a,b,c in itertools.product(e,repeat=3)]
# solution space: row-reduce
R=[[Fraction(x) for x in r] for r in rows if any(r)]; piv=[]
for c in range(n):
    p=next((i for i in range(len(piv),len(R)) if R[i][c]),None)
    if p is None: continue
    k=len(piv); R[k],R[p]=R[p],R[k]; R[k]=[x/R[k][c] for x in R[k]]
    for i in range(len(R)):
        if i!=k and R[i][c]: f=R[i][c]; R[i]=[x-f*y for x,y in zip(R[i],R[k])]
    piv.append(c)
print('pivot columns of integral equations (1,x,y,xy -> 0..3):',piv)
assert piv==[1,2,3]          # integrals are exactly nu = t*(coefficient of 1)
# such nu has nu(xy * a) = 0 for every a: degenerate
assert all(mul(e[3],a)[0]==0 for a in e)
print('ALL CHECKS PASSED')
