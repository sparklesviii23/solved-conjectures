from fractions import Fraction as F
# p(z)=sqrt(z) concave, endpoints chosen to make cube-root-free exact rational.
count=0
for i in range(1,40):
 for j in range(i+1,55):
  a,b=F(i,20)**2,F(j,20)**2; ell=b-a
  pa,pb=F(i,20),F(j,20); P=lambda z,p:F(2,3)*z*p
  tb=(P(b,pb)-P(a,pa))/ell;s=F(i+j,25)+tb
  c0,c1=s-pb-1,s-pa+1
  W0,W1=ell*(s-tb-c0),ell*(c1-s+tb)
  eh=(W0+W1)/(c1-c0);ch=c0+W0/eh
  assert eh==ell and ch==s-tb and pa<s-ch<pb
  x=tb*tb
  der=pa+(x-a)*(pb-pa)/ell-tb
  assert der<0
  assert der==(pa-tb)*(pb-tb)/(pa+pb)
  for e0,e1 in [(F(1,10000),F(1,10000)),(F(-1,10000),F(1,10000))]:
   ll=(W0+W1+e0+e1)/(c1-c0)
   assert abs(c0+(W0+e0)/ll-ch)<=F(1,10000)/ll
  count+=1
print(count,'exact adaptive-reconstruction and stability checks')
