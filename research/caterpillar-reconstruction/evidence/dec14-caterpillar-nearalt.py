"""Exact checks for nearalt.md. Uses pairs u+v*omega with omega^2+omega+1=0."""
from itertools import combinations
def add(X,Y):return X[0]+Y[0],X[1]+Y[1]
def mul(X,Y):
    a,b=X;c,d=Y
    return a*c-b*d,a*d+b*c-b*d
def without(X):
    a,b=map(sum,zip(*X))
    return [(a-c,b-d) for c,d in X]
def dot(X,Y):return list(map(mul,X,Y))
def raw(D,X):
    W=without(X)
    V=W
    for d in D:
        for _ in range(d):V=without(dot(X,V))
        V=dot(W,V)
    return tuple(map(sum,zip(*dot(X,V))))
def tests():
    Omega=[(1,0),(0,1),(-1,-1),(1,0)]
    Minus=[(1,0),(-1,0)]*2
    R=[(3,-1,1),(0,2,2),(3,7,1),(12,2,2)]
    for j in range(4,201):
        R.append(tuple(2*x+3*y for x,y in zip(R[j-3],R[j-4])))
    for b in range(2,201,2):
        A,d,e=R[b]
        assert min(A,d,e)>0 and d!=e and (A*A-3*d*e)%8==4
        # Compare direct scalar for T_b and T_1 T_b T_1 to 6 times entry 21.
        assert raw([b],Omega)==(3*e,0)
        assert raw([1,b,1],Omega)==(9*d,0)
    checks=[0]*4
    for r in range(3,9):
      for s in range(0,8):
        for U in combinations(range(1,r+s+1),r):
          E=tuple((-1)**(u-j-1) for j,u in enumerate(U))
          if abs(sum(E))!=r-2:continue
          tau=1 if sum(E)>0 else -1
          l=E.index(-tau)
          V=tuple(r+s+1-u for u in U[::-1])
          if r%2==s%2==0:
            T=sum((-1)**j*(u+v) for j,(u,v) in enumerate(zip(U,V)))
            x=U[l]; L=r+s+1
            assert T==-tau*sum((-1)**p*p for p in U+V)+2*tau*(-1)**x*(2*x-L)
          for b in (2,4,6,8):
             A,d,e=R[b]
             D=[b if j in U else 1 for j in range(1,r+s+1)]
             p,q=(1,0) if s%2==0 else (0,1)
             for x in reversed(E):
                y,z=(d,e) if x==1 else (e,d)
                p,q=A*p+3*y*q,z*p+A*q
             f=raw(D,Omega)
             assert f[1]==0 and f[0]*2**r==6*q*3**(s//2)
             if r%2==0:
                n=2+(b+1)*r+2*s
                N=n//2-1+sum((-1)**j*u for j,u in enumerate(U))
                assert raw(D,Minus)==(-4*(-3)**N,0)
             checks[(s%2)*2+r%2]+=1
    print('direct order classes by 2*(s mod 2)+(r mod 2):',checks)
    print('transfer rows at each even b up to 200 verified')
if __name__=='__main__':tests()
