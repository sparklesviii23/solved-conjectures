# vgen.py N : family V candidates (formulas in answer.md), a,b,c,e >= 1, d >= 0, every generator <= N.
import sys
Nb=int(sys.argv[1])
for e in range(1,Nb+1):
  for a in range(1,Nb//e+1):
    for b in range(1,Nb//e+1):
      for c in range(0,Nb+1):
        if b*c>Nb: break
        for d in range(0,Nb+1):
          n3=a*d+b*c
          if n3>Nb: break
          n=(b*e,a*e,n3,(e-1)*n3+e*(a*b-a-b))
          if min(n)<=1 or max(n)>Nb: continue
          print(*n,'a=%d b=%d c=%d d=%d e=%d'%(a,b,c,d,e))
