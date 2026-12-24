import sys; sys.path.insert(0,'.')
from satfam import pc
from brkj import closers
def cyc_all(r,w):
    S=[]
    for m in range(1,1<<r):
        pts=[i for i in range(r) if m>>i&1]
        if all(((pts[(k+1)%len(pts)]-pts[k])%r or r)<=w for k in range(len(pts))): S.append(m)
    return S
for (w,j) in [(4,2),(5,2),(6,2),(5,3),(4,1),(5,1)]:
    r=(j+1)*w+1; full=(1<<r)-1
    S=cyc_all(r,w); Sset=set(S)
    small=[A for A in S if pc(A)<=w]
    cands={}
    for A in small:
        top=full&~closers(A,r,j)
        free=top&~A; s=free
        while True:
            cands.setdefault(A|s,[]).append(A)
            if s==0: break
            s=(s-1)&free
    nonuniq=0; tot=0
    for Y in small:
        C=cands[Y]
        mins=[A for A in C if not any(B!=A and B&A==B for B in C)]
        tot+=1
        if len(mins)>1: nonuniq+=1
    print(w,j,'small',tot,'Y with >1 minimal candidate',nonuniq,flush=True)
