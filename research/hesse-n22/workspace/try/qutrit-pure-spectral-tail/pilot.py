import numpy as np
x=np.linspace(0,.35,1501)
y=np.linspace(0,.2,1201)
d,g=np.meshgrid(x,y)
b=.5-d;t=.5+g
delta=b*(d*d-g/2)
disc=(1-b)**2-4*(d*d-g/2)
c=(1-b-np.sqrt(np.maximum(0,disc)))/2
a=1-b-c
eta=(3*t-1)*g/(3*(t-b)*(t-c)+1.e-30)
mask=(delta>0)&(disc>=0)&(c<=b)&(a>=b)
def test(U,B):
 k=13.5+3*g/(delta+1.e-25)
 val=1.75-3.5*g-(1+6*g)/(8*k)+np.sqrt(12*(1-U)*6*np.maximum(0,delta)*64/42)-2.25*U*U
 j=np.argmin(np.where(mask&(b<B)&(val<=0),eta,100))
 print('U',U,'B',B,'eta',eta.flat[j],'b',b.flat[j],'t',t.flat[j],'minD0',2*(.5-B)*(1+12*(.5-B)**2)/(3*(2-2*B)*(1+4*(.5-B)**2)))
for U in [.935,.93,.92,.91,.9,.89,.88,.87,.86,.85,.84,.83,.82,.8]:
 p=.095; L=(np.sqrt(.5)+np.sqrt(.5-p)+np.sqrt(p))**2/3
 B=.5-np.sqrt((.5-.5*(1-(1-U)*L)**2)/2)
 test(U,B)
