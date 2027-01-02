exec(open('261interval2.py').read().split('def analyze(')[0])
for b,D,H0 in [(8,3,8),(10,2,127)]:
 M=1<<b
 cand=cands(b,D)
 from collections import Counter
 cert=[]
 seen=set()
 for h,hs in enumerate(cand):
  if h in seen:continue
  options=[]
  from math import gcd
  for x,y,ds in hs:
   if M<=3*x or 3*(H0*x+y)>(H0+2)*M:continue
   for u,v,dt in hs:
    if 4*u<M or M+2*x<3*u or (H0+2)*M+2*(H0*x+y)<3*(H0*u+v):continue
    mod=M//gcd(x,u,M)
    options.append((mod,sum(ds)+sum(dt),ds,dt))
  mod,_,ds,dt=min(options)
  assert h<mod
  seen.update(range(h,M,mod))
  a=''.join(map(str,ds)).rstrip('0')
  c=''.join(map(str,dt)).rstrip('0')
  cert.append((h,mod,a,c if a!=c else '-'))
 print('cert',len(cert))
 for c in sorted(cert,key=lambda x:(x[1],x[0])):print(*c)
