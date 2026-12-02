from fractions import Fraction as F
times=0
for i in range(1,20):
 a,b,c=F(i,25), F(i,40), F(i,80)
 for G in (F(1,2),F(1),F(7,3)):
    d=G*a; e=G*(b/12+a*a/4); f=G*(c/360+a*b/24)
    R=(a-c)/(a-b); t=1/G
    assert (d*t,12*e*t-3*d*d*t*t,360*f*t-180*d*e*t*t+45*d**3*t**3)==(a,b,c)
    assert 45*d**3*t*t+(-180*d*e+3*R*d*d)*t+360*f-d-R*(12*e-d)==0
    times+=1
print(f'{times} rational coefficient and quadratic checks')
