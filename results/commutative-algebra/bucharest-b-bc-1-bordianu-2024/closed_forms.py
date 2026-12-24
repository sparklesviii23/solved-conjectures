import sympy as sp
from math import comb
n=sp.symbols('n')
def C(a,b):  # binomial as polynomial in n, b fixed nonneg int
    return sp.binomial(a,b).expand(func=True) if b>=0 else 0
def ff(a,b): return sp.expand(sp.prod([a-i for i in range(b)])/sp.factorial(b))
def alphaI(j): return ff(n,j)-ff(n-j+1,j)
def alphaJ(j):  # C(n,j) - C(n-j,j) - C(n-j-1,j-1), valid for 1 <= j < n
    if j==0: return sp.Integer(0)
    return ff(n,j)-ff(n-j,j)-ff(n-j-1,j-1)
def beta(alpha,q,k): return sp.factor(sp.expand(sum((-1)**(k-j)*ff(q-j,k-j)*alpha(j) for j in range(k+1))))
out=[]
for fam,alpha,qf in (('I',alphaI,lambda s:(2*n+1-((2*s+1)%3))/3),('J',alphaJ,lambda s:(2*n-((2*s)%3))/3)):
  for s in range(3):
    q=sp.nsimplify(qf(s))
    for k in range(2,7):
      e=beta(alpha,q,k)
      # numeric check
      for nv in [s+3*t for t in range(3,12)]:
        qv=(2*nv+1)//3 if fam=='I' else (2*nv)//3
        if fam=='I': a=[comb(nv,j)-comb(nv-j+1,j) for j in range(k+1)]
        else: a=[0]+[comb(nv,j)-nv*comb(nv-j,j)//(nv-j) for j in range(1,k+1)]
        bv=sum((-1)**(k-j)*comb(qv-j,k-j)*a[j] for j in range(k+1))
        assert e.subs(n,nv)==bv,(fam,s,k,nv)
      print(fam,'n=%d mod 3'%s,'q=',q,'k=%d:'%k,e)
