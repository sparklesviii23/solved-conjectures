from fractions import Fraction as F
times = 0
for s in (F(1,4), F(1,3), F(1,2), F(2,3), F(3,4)):
  for t in (F(1,4), F(1,3), F(1,2), F(2,3), F(3,4)):
    for g in (F(1), F(2), F(3)):
      for vm,vp in [(F(1,8), F(1,5)),(F(1,5),F(1,8)),(F(1,8),F(1,8))]:
        a,b=g*vm*s*s,g*vp*(1-s)**2
        H=lambda x:a/x**2-b/(1-x)**2
        assert H(s)==g*(vm-vp)
        assert abs(H(s)-H(t))>=2*(a+b)*abs(s-t)
        times+=1
print(f'{times} rational shared-contrast identities and slope bounds')
