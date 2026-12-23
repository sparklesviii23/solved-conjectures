import sys,numpy as np
from local import soliton
p,g,W=map(int,sys.argv[1:4])
s=soliton(p,g,W); A,C=s['A'],s['C']
J,K=np.nonzero(C); k0=max(0,K.min()-4); k1=K.max()+6
for j in range(0,J.max()+3):
    line=''
    for k in range(k0,k1):
        if k>=A.shape[1]-j: line+=' '; continue
        x=A[j,k]; ch='.' if x==0 else ('-' if x==1 else (str(x) if x<10 else chr(55+x)))
        if x>=2 and not C[j,k]: ch='*'
        line+=ch
    print(' '*(j)+ ' '.join(line))   # brick layout: shift each row by half cell
