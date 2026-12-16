import random, sys
def rank(rows,p):
    rows=[r[:] for r in rows]; r=0; m=len(rows[0])
    for c in range(m):
        piv=None
        for i in range(r,len(rows)):
            if rows[i][c]%p: piv=i;break
        if piv is None: continue
        rows[r],rows[piv]=rows[piv],rows[r]
        inv=pow(rows[r][c],p-2,p)
        rows[r]=[x*inv%p for x in rows[r]]
        for i in range(len(rows)):
            if i!=r and rows[i][c]%p:
                f=rows[i][c]; rows[i]=[(a-f*b)%p for a,b in zip(rows[i],rows[r])]
        r+=1
    return r
def mul(A,B,p):
    n=len(A); return [[sum(A[i][k]*B[k][j] for k in range(n))%p for j in range(n)] for i in range(n)]
def inv(A,p):
    n=len(A); M=[A[i][:]+[int(i==j) for j in range(n)] for i in range(n)]
    for c in range(n):
        piv=next((i for i in range(c,n) if M[i][c]%p),None)
        if piv is None: return None
        M[c],M[piv]=M[piv],M[c]; iv=pow(M[c][c],p-2,p); M[c]=[x*iv%p for x in M[c]]
        for i in range(n):
            if i!=c and M[i][c]: f=M[i][c]; M[i]=[(a-f*b)%p for a,b in zip(M[i],M[c])]
    return [r[n:] for r in M]
def E(i,j,N):
    M=[[0]*N for _ in range(N)]; M[i][j]=1; return M
def h_basis(n):
    N=n+1; B=[E(0,j,N) for j in range(N)]+[E(i,n,N) for i in range(1,N)]
    return B
def check_subalg(B,p):
    N=len(B[0]); flat=[sum(b,[]) for b in B]; r=rank(flat,p)
    for X in B:
        for Y in B:
            Z=[[(a-b)%p for a,b in zip(r1,r2)] for r1,r2 in zip(mul(X,Y,p),mul(Y,X,p))]
            if rank(flat+[sum(Z,[])],p)>r: return False
    return True
# Verify: h' = T h T^{-1}, T = I + E_{N,1}, h = span{E_1j, E_iN}; gl(N) = gl(n) (+) h', h' closed under bracket.
allok=True
for p in [2,3,5,7,1000003]:
    for n in range(1,9):
        N=n+1; T=[[int(i==j) for j in range(N)] for i in range(N)]; T[N-1][0]=1
        Ti=inv(T,p); hp=[mul(mul(T,X,p),Ti,p) for X in h_basis(n)]
        gl=[E(i,j,N) for i in range(n) for j in range(n)]
        ok = check_subalg(hp,p) and rank([sum(M,[]) for M in gl+hp],p)==N*N and len(hp)==2*n+1
        allok &= ok
        print("p=%d n=%d complement=%s"%(p,n,ok))
print("ALL OK" if allok else "FAIL")
