# D_i = P*q^{i(2i+1)} [T_i(1-q^{2i+1}) - T_{i+1} q^{4i+3}(1-q^{2i+3})], P=(q^2;q^4)/(q;q)
import sys
M=int(sys.argv[1])
P=[0]*(M+1);P[0]=1
for e in range(1,M+1):
    if e%4==2: continue  # skip factors that cancel
    for n in range(e,M+1): P[n]+=P[n-e]
T=lambda i:i*(i+1)//2
for i in range(1,16):
    D=[0]*(M+1); s=i*(2*i+1)
    for e,c in [(0,T(i)),(2*i+1,-T(i)),(4*i+3,-T(i+1)),(6*i+6,T(i+1))]:
        for n in range(s+e,M+1): D[n]+=c*P[n-s-e]
    neg=[n for n in range(M+1) if D[n]<0]
    print(i,'neg count',len(neg),neg[:8])
