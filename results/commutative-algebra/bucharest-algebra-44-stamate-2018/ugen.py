# ugen.py N : family U candidates (formulas in answer.md), params A,L,M,N >= 0, every generator <= N.
import sys
Nb=int(sys.argv[1])
for A in range(0,Nb+1):
  for L in range(0,Nb+1):
    for M in range(0,Nb+1):
      if A*(M+1)-2>Nb and A>0: break
      for N in range(0,Nb+1):
        n=(L*N+M+N-1, A*(M+1)+N-2, A*N*(L+1)-2*A-N+2, A*(L+1)*(M+1)-2*L-M-1)
        if L*N+M+N-1>Nb: break
        if min(n)<=1 or max(n)>Nb: continue
        print(*n,'A=%d L=%d M=%d N=%d'%(A,L,M,N))
