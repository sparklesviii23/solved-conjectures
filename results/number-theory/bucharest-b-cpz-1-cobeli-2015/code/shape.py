import numpy as np, sys
from comp import tri, HEX
from scipy import ndimage
p=int(sys.argv[1]); g=int(sys.argv[2]); K=int(sys.argv[3]); m=int(sys.argv[4]) if len(sys.argv)>4 else p**g
A=tri(p,K); M=A>=2
lab,n=ndimage.label(M,structure=HEX)
c=lab[0,m-1]
J,Kk=np.nonzero(lab==c)
print('root',m,'v',A[0,m-1],'cells',len(J),'rows',J.min()+1,J.max()+1,'cols',Kk.min()+1,Kk.max()+1,'maxval in comp',A[lab==c].max())
if len(sys.argv)>5:
  j0,j1=0,J.max()+2; k0,k1=max(0,Kk.min()-3),Kk.max()+4
  for j in range(j0,min(j1,K)):
    s=''
    for k in range(k0,k1):
        x=A[j,k]
        ch='.' if x==0 else ('-' if x==1 else (str(x) if x<10 else chr(55+x)))
        if x>=2 and lab[j,k]!=c: ch=ch.lower() if ch.isalpha() else '*'
        s+=ch
    print(' '*(j//1 if False else 0)+s)
