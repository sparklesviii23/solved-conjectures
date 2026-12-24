import sys; sys.path.insert(0,'.')
from satfam import pc
from brkj import closers
from collections import Counter
r=int(sys.argv[2]); j=1
st={}
for line in open(sys.argv[1]):
    F,G=[int(x,16) for x in line.split()]
    s=pc(F)
    U=((1<<r)-1)&~closers(F,r,j)&~F
    us=[i for i in range(r) if U>>i&1]; q=len(us)
    inV=[(G>>u)&1 for u in us]
    def maxrun(b):
        best=0
        for k in range(q):
            run=0
            while run<q and inV[(k+run)%q]==b: run+=1
            best=max(best,run)
        return best
    st.setdefault(s,Counter())[(maxrun(1),maxrun(0))]+=1
for s in sorted(st): print(s,dict(st[s]))
