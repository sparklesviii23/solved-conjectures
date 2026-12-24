import pickle,sys
d=int(sys.argv[1]); w=d-1; n=2*w+1
sol=pickle.load(open(f"$TMPDIR","rb"))
from collections import Counter
C=Counter()
for A,T in sol:
    el=[i for i in range(n) if (A>>i)&1]; a=len(el)
    gaps=[(el[i]-el[i-1])%n or n for i in range(a)]
    lam=[]
    for i in range(a):
        x=0
        while (T>>((el[i]-x-1)%n))&1: x+=1
        lam.append(x)
    # canonical rotation of (gaps,lam) pairs
    pairs=list(zip(gaps,lam))
    can=min(tuple(pairs[i:]+pairs[:i]) for i in range(a))
    C[can]+=1
for k in sorted(C,key=lambda t:(len(t),t)): print(len(k),C[k],k)
