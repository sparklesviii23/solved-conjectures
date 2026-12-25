"""Exact Python checks on a small triangle, including every threshold endpoint."""
N=200
E=[[0]*(N+2) for _ in range(N+2)]
E[0][0]=1
for k in range(1,N+2):
    for n in range(k,N+2):
        for j in range(n-k+2):
            E[n][j]+=E[n-k][j]+(k*E[n-k][j-1] if j else 0)
assert E[5][0]==7
fails=[]
for n in range(1,N+1):
    a,e,b=E[n-1:n+2]
    assert e[1]==n*e[0]
    for j in range(1,n+1):
        if e[j]**2 < a[j]*b[j]:
            fails.append((n,j))
            assert j==1 and n<=23 or j==2 and n<=17
        if n>=2:
            assert e[j]**2*(n*n-1)*a[0]*b[0]>=a[j]*b[j]*n*n*e[0]**2
print("E(5)",E[5][:6])
print("failures without exclusions",fails)
print("passed through",N)
