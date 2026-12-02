from fractions import Fraction as F
times=0
for L in range(2,31):
 for x in range(1,11):
    w=[F(x),1-F(x)]
    A=sum(map(abs,w)); u=1-F(1,4)/(A*L)
    P=w[0]*u+w[1]*u**L
    assert P>=F(3,4)
    t=[F(1,2),F(1,2)]
    assert sum(a*a/z for a,z in zip(w,t))>=A*A
    times+=1
print(f'{times} rational endpoint and signed variance inequalities')
