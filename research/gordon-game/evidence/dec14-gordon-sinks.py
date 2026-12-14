from functools import lru_cache
def itr(x):
 while x:
  y=x&-x;yield y.bit_length()-1;x-=y
def at(p,x):return 1<<(x%p)
def game(p,mode=0,nu=None,diagnose=False):
 O=(1<<p)-2
 @lru_cache(None)
 def neg(y):
  return sum(1<<(p-b) for b in itr(y))
 def L(D,Y,k):
  z=neg(Y)<<k
  return D&(z|(z>>p))
 @lru_cache(None)
 def w(D,Y,k):
  r=D.bit_count()
  for d in (itr(L(D,Y,k)) if k else [1]):
   v=(k-d)%p
   A=D^(1<<d);U=Y^(1<<v)
   ok=False
   for b in itr(L(A,U,v)):
    z=(v-b)%p
    B=A^(1<<b);V=U^(1<<z)
    F=L(D,Y,z)
    if not F & ~(at(p,b)|at(p,-b)|at(p,d)):
     # B winning only if terminal criterion met
     s = int(bool(F&at(p,d)))+2*int(bool(F&at(p,b)))+4*int(bool(F&at(p,-b)))
     ok=(mode>>s)&1
    else:
     ok=w(B,V,z)
    if ok:break
   if not ok:return False
  return True
 return w(O,O,0),w.cache_info().currsize
if __name__=='__main__':
 for mask in [127,223,247,254,253,251,239,191,95,119,215]:
  outcome,size=game(17,mask)
  print(mask,outcome,size)
  assert outcome==(mask in (127,223,247))
