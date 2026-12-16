# Replay: python3 -I ejp.py N J  -- e_jp(n) = sum over partitions of n of e_j(parts); check Conj 4 and 5 of arXiv:2408.13346
import sys
N,J=int(sys.argv[1]),int(sys.argv[2])
# A[n] = polynomial in t (list of J+1 ints): sum_lambda prod (1+t*part), GF prod_m 1/(1-(1+tm)q^m)
A=[[0]*(J+1) for _ in range(N+1)]; A[0][0]=1
for m in range(1,N+1):
    for n in range(m,N+1):
        B=A[n-m]; C=A[n]
        for j in range(J+1):
            C[j]+=B[j]+(m*B[j-1] if j>0 else 0)
p=[A[n][0] for n in range(N+1)]
fails4=[];fails5a=[];fails5b=[]
for j in range(1,J+1):
    e=[A[n][j] for n in range(N+1)]
    for n in range(1,N):
        if e[n]**2 < e[n-1]*e[n+1]: fails4.append((j,n))
        # (e_n/p_n)^2 >= (e_{n-1}/p_{n-1})(e_{n+1}/p_{n+1})
        if e[n]**2*p[n-1]*p[n+1] < e[n-1]*e[n+1]*p[n]**2: fails5a.append((j,n))
        if n>1 and e[n]**2*(n-1)*p[n-1]*(n+1)*p[n+1] < e[n-1]*e[n+1]*(n*p[n])**2: fails5b.append((j,n))
print('Conj4 failures (j,n):',fails4)
print('Conj5(i) failures:',fails5a)
print('Conj5(ii) failures (n>1):',fails5b)
