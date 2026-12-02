from fractions import Fraction as F
times=0
for k in range(20,41):
 l=F(13,60)*(1+F(1,2**k))
 m=[l/2,5*l/16,7*l/32]
 a,b,c=m
 t=F(13,60)/l
 assert t!=1 and t>0
 d,e,f=a,b/12+a*a/4,c/360+a*b/24
 u,v,w=d*t,12*e*t-3*d*d*t*t,360*f*t-180*d*e*t*t+45*d**3*t**3
 assert (u-w)/(u-v)==(a-c)/(a-b)==F(3,2)
 assert F(1)>u>v>w>0
 assert u*w>v*v and (1-u)*(v-w)>(u-v)**2
 scale=(a-b)/(u-v); offset=2+a-scale*u
 assert scale>0 and offset>0
 assert [offset+scale*i for i in [u,v,w]]==[2+i for i in m]
 times+=1
print(f'{times} rational distinct candidate/strict moment and monitor checks')
