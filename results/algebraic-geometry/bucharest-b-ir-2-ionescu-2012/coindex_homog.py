# List rational homogeneous G/P_k (P_k maximal parabolic, so Picard number 1) with small coindex n+1-i,
# where i = <sum of roots of the unipotent radical, alpha_k^vee> is the index w.r.t. the ample generator.
# Run: python3 -I coindex_homog.py
def cartan(t,n):
    A=[[0]*n for _ in range(n)]
    for i in range(n): A[i][i]=2
    def link(i,j,a=-1,b=-1): A[i][j]=a; A[j][i]=b
    if t in "ABCD":
        for i in range(n-2): link(i,i+1)
        if t=="A": link(n-2,n-1)
        if t=="B": A[n-2][n-1]=-1; A[n-1][n-2]=-2   # alpha_n short: <a_n^v,a_{n-1}>=-2
        if t=="C": A[n-2][n-1]=-2; A[n-1][n-2]=-1
        if t=="D": link(n-3,n-1); A[n-2][n-1]=A[n-1][n-2]=0
        if t=="D": link(n-3,n-2)
    if t=="E":
        # Bourbaki: 1-3-4-5-6(-7-8), 2-4
        for (i,j) in [(0,2),(2,3),(3,4),(1,3)]+[(k,k+1) for k in range(4,n-1)]: link(i,j)
    if t=="F": link(0,1); A[1][2]=-1; A[2][1]=-2; link(2,3)
    if t=="G": A[0][1]=-3; A[1][0]=-1
    return A
def posroots(A):
    n=len(A); roots=[tuple(int(i==j) for j in range(n)) for i in range(n)]; S=set(roots); k=0
    while k<len(roots):
        b=roots[k]; k+=1
        for i in range(n):
            q=0; c=list(b)
            while True:
                c[i]-=1
                if tuple(c) in S: q+=1
                else: break
            p=q-sum(b[j]*A[i][j] for j in range(n))
            if p>0:
                nb=list(b); nb[i]+=1; nb=tuple(nb)
                if nb not in S: S.add(nb); roots.append(nb)
    return roots
out=[]
for t,ns in [("A",range(2,12)),("B",range(2,12)),("C",range(3,12)),("D",range(4,12)),("E",[6,7,8]),("F",[4]),("G",[2])]:
    for n in ns:
        A=cartan(t,n); R=posroots(A)
        for k in range(n):
            U=[r for r in R if r[k]>0]
            s=[sum(r[j] for r in U) for j in range(n)]
            idx=sum(s[j]*A[k][j] for j in range(n))
            d=len(U); out.append((d+1-idx,t,n,k+1,d,idx))
print("sanity: E6/P1, F4/P4, G2/P2 ->",[(o[1:]) for o in out if (o[1],o[2],o[3]) in [("E",6,1),("F",4,4),("G",2,2)]])
for o in sorted(out):
    if o[0]<=4: print("coindex %d: %s%d/P%d dim %d index %d"%o)
