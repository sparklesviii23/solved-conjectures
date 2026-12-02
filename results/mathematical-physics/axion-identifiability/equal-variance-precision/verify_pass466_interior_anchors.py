from fractions import Fraction as F
times=0
for i in range(1,100):
 c=F(i,100); m1=c+c*(1-c)/12
 v=m1-3*m1*m1*(m1-c)/c
 assert m1*m1<v<m1
 m2=v+(m1-v)*(m1-c)/ (1000*m1)
 t=c*(m1-m2)/(3*m1*m1*(m1-c))
 e=m2/12+m1*m1/4
 a,b=m1*t,12*e*t-3*m1*m1*t*t
 assert t>0 and t!=1 and a>c and a*a<b<a<1
 assert (c-b)/(c-a)==(c-m2)/(c-m1)
 A=(c-m1)/(c-a); B=2+c-A*c
 assert A>0 and [B+A*u for u in (c,a,b)]==[2+u for u in (c,m1,m2)]
 times+=1
print(f'{times} rational interior-anchor exact aliases')
