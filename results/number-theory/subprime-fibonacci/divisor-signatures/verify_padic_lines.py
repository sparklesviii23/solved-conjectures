from itertools import product

def times(a,b):
 return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],
         a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
checks=0
for n in range(1,5):
 for word in product((1,2,3), repeat=n):
  for p in (2,3):
   a=(1,0,0,1); q=1; earlier=[]
   for d in word:
    a=times(a,(-1,d,1,0))
    if d==p:q*=p
    if q==1:continue
    cols=((a[0],a[2]),(a[1],a[3]))
    direction=next((v for v in cols if any(x%p for x in v)),None)
    if direction is None:break
    image={((a[0]*x+a[1]*y)%q,(a[2]*x+a[3]*y)%q) for x,y in product(range(q),repeat=2)}
    assert image=={tuple(x*z%q for z in direction) for x in range(q)}
    assert all((v[0]*direction[1]-v[1]*direction[0])%old==0 for old,v in earlier)
    earlier.append((q,direction)); checks+=1
assert checks==461
print(f"{checks} exact residue-line checks")
