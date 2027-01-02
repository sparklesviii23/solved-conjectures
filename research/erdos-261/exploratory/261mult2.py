exec(open('261mult.py').read().split('for D in (2,3)')[0])
for D in (2,3):
 missing=[0]
 for b in range(1,17):
  M=1<<b
  missing=[h+t*(M//2) for h in missing for t in (0,1)]
  def solve(h,b,x,y,ds):
   if 3*x>M or 4*(x+3*(1<<b))<M:return None
   if b==0:
    if 4*x>=M and 3*x<=M and (h*x+y)%M==0:return ds
    return None
   for d in range(0,(D if M!=1<<b else 0)+1):
    m=d<<(b-1)
    ret=solve(h,b-1,x+m,y+m*(M.bit_length()-b),ds+[d])
    if ret:return ret
  found={h:solve(h,b,0,0,[]) for h in missing}
  missing=[h for h in missing if not found[h]]
  print(D,b,len(missing),missing[:10])
  if not missing:break
