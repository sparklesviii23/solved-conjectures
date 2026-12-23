import numpy as np, sys
def vp(n,p):
    c=0
    while n%p==0: n//=p; c+=1
    return c
def tri(p,K):
    r=np.array([vp(n,p) for n in range(1,K+1)],dtype=np.int16)
    rows=[r]
    for j in range(1,K):
        r=np.abs(r[:-1]-r[1:]); rows.append(r)
    return rows
p=int(sys.argv[1]); K=int(sys.argv[2]); W=int(sys.argv[3]) if len(sys.argv)>3 else K
rows=tri(p,K)
for j,r in enumerate(rows[:W]):
    s=''.join('.' if x==0 else ('-' if x==1 else (str(x) if x<10 else chr(55+x))) for x in r[:W])
    print(' '*0+s)
