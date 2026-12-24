# Independent check of a Stanley decomposition: file lines "G n m u v ... D d K k F:G F:G ..."
# Checks: every interval [F,G] lies in P, intervals pairwise disjoint, together with singletons
# {H} (H in P, |H| >= d, uncovered) they cover P; every top has size >= d. Prints one line per graph.
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from poset import *
bad=0; tot=0
for line in open(sys.argv[1]):
    a=line.split(); n,m=int(a[1]),int(a[2]); E=[(int(a[3+2*i]),int(a[4+2*i])) for i in range(m)]
    i=3+2*m; assert a[i]=='D'; d=int(a[i+1]); ivs=[tuple(map(int,x.split(':'))) for x in a[i+4:]]
    P=set(poset(n,E)); g=len(indsets(n,E)); cov={}
    ok=True
    for F,Gt in ivs:
        if F&~Gt or Gt not in P or pc(Gt)<d: ok=False; break
        X=Gt&~F; Y=X
        while True:
            H=F|Y
            if H in cov or H not in P: ok=False; break
            cov[H]=1
            if Y==0: break
            Y=(Y-1)&X
        if not ok: break
    if ok:
        for H in P:
            if H not in cov and pc(H)<d: ok=False; break
    tot+=1; bad+= not ok
    print(n,E,'g',g,'gamma',gamma(n,g),'d',d,'intervals',len(ivs),'VALID' if ok else 'INVALID')
print('checked',tot,'invalid',bad)
