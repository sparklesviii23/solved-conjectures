# t02gen.py N : T02 candidate generators (formulas in answer.md, family T), all params with
# every generator <= N. Params A,B,C,P >= 1, Q >= 0, R >= 1 (boundary values included on purpose).
import sys
N=int(sys.argv[1])
for B in range(1,N+1):
  for P in range(1,N+1):
    if B+P>N: break
    for Q in range(0,N+1):
      if B*(1+Q)+P*(Q+1)>N: break
      for C in range(1,N+1):
        n1=B*(C+Q)+P*(Q+1)
        if n1>N: break
        for R in range(1,N+1):
          if B*C*(R-1)+P*R>N: break
          for A in range(1,N+1):
            n2=A*P*(Q+1)+B*(Q*(R-1)-1); n3=A*(C+Q)-Q*(R-1)+1; n4=A*P*(C-1)+B*C*(R-1)+B+P*R
            if n2>N+B and n3>N and n4>N: break
            if min(n1,n2,n3,n4)<=1 or max(n1,n2,n3,n4)>N: continue
            print(n1,n2,n3,n4,'A=%d B=%d C=%d P=%d Q=%d R=%d'%(A,B,C,P,Q,R))
