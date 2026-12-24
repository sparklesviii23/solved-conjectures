# Minimal facet size of the complex P_{T/I} versus gamma (Remark 2.3 of the source:
# a face with no face of size d above it forces sdepth < d; a facet of size f gives sdepth <= f).
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from poset import *
for line in open(sys.argv[1]):
    n,E=parse(line); P=set(poset(n,E)); g=len(indsets(n,E)); gam=gamma(n,g)
    fac=[H for H in P if not any((H|1<<i) in P for i in range(2*n) if not H>>i&1)]
    mf=min(pc(H) for H in fac); ex=min(fac,key=pc)
    A=[i+1 for i in range(n) if ex>>i&1]; B=[i+1 for i in range(n) if ex>>(n+i)&1]
    print(n,[(u+1,v+1) for u,v in E],'g',g,'gamma',gam,'minfacet',mf,'e.g. s',A,'t',B,'<-- minfacet<gamma' if mf<gam else '')
