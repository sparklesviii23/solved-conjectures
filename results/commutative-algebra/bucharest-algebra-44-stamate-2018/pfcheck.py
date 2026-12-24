# pfcheck.py N : for every in-domain family member with generators <= N (gcd 1), compare the
# pseudo-Frobenius numbers predicted in answer.md (PF = W - n1, W = socle degrees of the
# staircase) with PF computed by check4 (pfcheck_in.txt -> pfcheck_out.txt).
import sys, subprocess
from math import gcd
from functools import reduce
N=int(sys.argv[1])
_d={"__name__":"d"}; exec(open('domains.py').read(), _d)
rows=[]
def add(fam,n,pf,par):
    if min(n)>1 and max(n)<=N and reduce(gcd,n)==1 and len(set(n))==4: rows.append((fam,n,sorted(pf),par))
for a in range(2,N):
  for b in range(2,N):
    for al3 in range(1,N):
      for be3 in range(1,N):
        if min(al3,be3)!=1 or al3+be3>N: continue
        for al4 in range(1,N):
          for be4 in range(1,N):
            if min(al4,be4)!=1: continue
            gp=al3*al4+al3*be4+be3*be4
            if gp*max(a,b)>N: break
            n=(b*gp,a*gp,(a+b)*al4+a*be4,b*(al3+be3)+a*be3)
            if max(n)>N: continue
            w=[(b-1)*n[1]+(al3+be3-1)*n[2]+(be4-1)*n[3],(b-1)*n[1]+(al3-1)*n[2]+(al4+be4-1)*n[3]]
            add('F1',n,[x-n[0] for x in w],(a,b,al3,be3,al4,be4))
for a in range(1,N):
  for e in range(1,N):
    for f in range(2,N):
      if (a+1)*(e+1)+f>N: break
      for b in range(1,N//(e+f+1)+1):
        for c in range(1,N//(f+1)+1):
          n=(b*(e+f+1)+c*(f+1)+f,(a+1)*(e+1)+f,f*((a+1)*(c+1)+a*b)+c*(a+1),(e+1)*(1+a+a*b+a*c)+c*e)
          if max(n)>N: continue
          w=[(b+c-1)*n[1]+f*n[3],(b+c)*n[1]+(f-1)*n[3]]
          add('F2',n,[x-n[0] for x in w],(a,b,c,e,f))
for B in range(1,N):
  for P_ in range(1,N):
    for Q in range(1,N):
      if B*(1+Q)+P_*(Q+1)>N: break
      for C in range(1,N):
        if B*(C+Q)+P_*(Q+1)>N: break
        for R in range(2,N):
          if B*C*(R-1)+P_*R>N: break
          for A in range(R,N+1):
            if not _d['inT'](A,B,C,P_,Q,R): continue
            n=(B*(C+Q)+P_*(Q+1),A*P_*(Q+1)+B*(Q*(R-1)-1),A*(C+Q)-Q*(R-1)+1,A*P_*(C-1)+B*C*(R-1)+B+P_*R)
            if A*P_*(Q+1)-B>N: break
            w=[C*n[1]+(B-1)*n[2],(P_+B-1)*n[2]+(Q-1)*n[3],(P_-1)*n[2]+Q*n[3]]
            add('T',n,[x-n[0] for x in w],(A,B,C,P_,Q,R))
for A in range(2,N):
  for L in range(1,N):
    for M in range(1,N):
      if A*(M+1)>N+2: break
      for Nn in range(2,N):
        if L*Nn+M+Nn-1>N: break
        if not _d['inU'](A,L,M,Nn): continue
        n=(L*Nn+M+Nn-1,A*(M+1)+Nn-2,A*Nn*(L+1)-2*A-Nn+2,A*(L+1)*(M+1)-2*L-M-1)
        w=[M*n[2],L*n[1]+(Nn-2)*n[3],(L-1)*n[1]+(Nn-1)*n[3]]
        add('U',n,[x-n[0] for x in w],(A,L,M,Nn))
for e in range(2,N):
  for a in range(2,N//e+1):
    for b in range(2,N//e+1):
      for c in range(0,a):
        for d in range(0,N):
          n3=a*d+b*c
          if n3>N: break
          if not _d['inV'](a,b,c,d,e): continue
          n=(b*e,a*e,n3,(e-1)*n3+e*(a*b-a-b))
          add('V',n,[n[3]-x for x in n[:3]],(a,b,c,d,e))
inp='\n'.join(' '.join(map(str,n)) for _,n,_,_ in rows)+'\n'
out=subprocess.run(['./check4'],input=inp,capture_output=True,text=True).stdout.strip().split('\n')
bad=0; cnt={}
for (fam,n,pf,par),line in zip(rows,out):
    got=sorted(map(int,line.split('PF=')[1].split(','))) if 'PF=' in line else None
    cls=line.split('|')[1].split()[2] if 'e=4' in line else 'e<4'
    ok = got==pf and cls=='NG'
    cnt.setdefault(fam,[0,0]); cnt[fam][0]+=1; cnt[fam][1]+=ok
    if not ok:
        bad+=1
        if bad<=5: print('MISMATCH',fam,n,par,pf,line)
for k,v in cnt.items(): print(f'{k}: {v[0]} members (gcd 1, gens <= {N}); predicted PF correct and class NG non-AS: {v[1]}')
