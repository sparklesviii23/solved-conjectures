import runpy,itertools,sympy as s
m=runpy.run_path(str(__import__('pathlib').Path(__file__).with_name('replay.py'))); J=m['J']; D=m['nz']; a,b,c,d,e,f,g,h,i=(m[x] for x in 'abcdefghi')
rows=set()
from collections import defaultdict
for bits in itertools.product((0,1), repeat=3):
  coeffs=defaultdict(lambda:[0]*5)
  for words,p in D.items():
    deg=tuple(sum(bits[ord(t)-65] for t in w) for w in words)
    if max(deg)>1:continue
    for j,z in enumerate(J):
      if p==s.expand(z):coeffs[deg][j]+=1
      if p==-s.expand(z):coeffs[deg][j]-=1
  rows|={tuple(v) for v in coeffs.values()}
rows=sorted(rows);print(rows);print('rank',s.Matrix(rows).rank())
assert s.Matrix(rows).rank() == 5
k,r,k1,r1,k2,r2=s.symbols('k r k1 r1 k2 r2')
M=lambda k,r:s.Matrix([[k+r,k+r-1],[-k,1-k]])
P=s.Matrix([[1,0],[-1,1]])
assert s.simplify(P.inv()*M(k,r)*P-s.Matrix([[1,k+r-1],[0,r]]))==s.zeros(2)
assert s.simplify(M(k1,r1)*M(k2,r2)-M(k2+r2*k1,r1*r2))==s.zeros(2)
