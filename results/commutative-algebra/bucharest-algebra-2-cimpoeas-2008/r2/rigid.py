import sys; sys.path.insert(0,'.')
from satfam import pc
def cycfam(r,w):
    S=set()
    for m in range(1,1<<r):
        pts=[i for i in range(r) if m>>i&1]
        if all(((pts[(k+1)%len(pts)]-pts[k])%r or r)<=w for k in range(len(pts))): S.add(m)
    return S
def match(F,r):
    # F elements '(' ; returns (closers mask, unmatched ')' mask) assuming |F|<r/2
    seq=[F>>i&1 for i in range(r)]
    stack=[]; cl=0; matched=set()
    for t in range(2*r):
        i=t%r
        if seq[i]:
            if t<r: stack.append(i)
        else:
            if stack and i not in matched:
                o=stack.pop(); matched.add(i); matched.add(o); cl|=1<<i
    return cl
for w in range(3,8):
    r=2*w+1
    S=cycfam(r,w)
    small=[A for A in S if pc(A)<=w]
    cl={A:match(A,r) for A in small}
    # rigid: A in S and no proper "upward-closed removal" in S. Compute via: A rigid iff no A' in S, A' != A, with A' subset A and A subset Z\Cl(A') ... i.e. A in interval of A'
    full=(1<<r)-1
    cnt={}
    # for each small A, interval [A, full & ~cl[A]]; count coverage of each Y in S
    cover={}
    for A in small:
        top=full&~cl[A]
        free=top&~A
        s=free
        while True:
            Y=A|s
            cover.setdefault(Y,[]).append(A)
            if s==0: break
            s=(s-1)&free
    rigid=[A for A in small if cover[A]==[A]]
    cov2={}
    for A in rigid:
        top=full&~cl[A]; free=top&~A; s=free
        while True:
            Y=A|s; cov2[Y]=cov2.get(Y,0)+1
            if s==0: break
            s=(s-1)&free
    bad0=sum(1 for Y in S if pc(Y)<=w and cov2.get(Y,0)==0)
    badm=sum(1 for Y in S if cov2.get(Y,0)>1)
    badm_small=sum(1 for Y in S if cov2.get(Y,0)>1 and pc(Y)<=w)
    print(w,'rigid',len(rigid),'uncovered small',bad0,'multi',badm,'multi small',badm_small,flush=True)
