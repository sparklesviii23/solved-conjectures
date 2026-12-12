from verifyk import *
from collections import Counter
data=load(sys.argv[1])
d,alpha,lo,hi=plain(data)
for key,gen in [('gram4',((mode,k,None,g) for mode,k,g in split.pieces(d,0))),('minor',minor_lists(d)),('kernel',kernel_lists(d))]:
    it=iter(data[key]);counts=Counter();vt=Counter()
    for mode,k,t,g in gen:
        name=mode,k,(len(t) if type(t)==tuple else t)
        n=len(g);counts[name]+=n
        for i in range(n):
            for j in range(i+1):
                q=next(it)
                if i==j:vt[name]+=q
    print(key)
    for name in sorted(vt):print(name,counts[name],round(vt[name]/data['scale'],8))
    assert next(it,None) is None
