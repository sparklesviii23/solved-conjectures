from weights import *
from verify3 import schemes
from collections import defaultdict
def survey(fname):
    d=load(fname)
    n,inc,al,lo,hi=config(d)
    gram=np.array(d['gram'])/d['scale'];gram4=np.array(d['gram4'])/d['scale']
    stats=defaultdict(lambda:np.zeros(6))
    def addrow(key,g,k):
        m=k*(k+1)//2
        l=g[:m]
        a=np.zeros((k,k));a[np.tril_indices(k)]=l
        w=np.linalg.eigvalsh(a+np.tril(a,-1).T)
        stats[key]+=np.array([m,1,k,w.sum(),sum(w>1.e-7),sum(w>1.e-5)])
        return g[m:]
    for kind,k,g in split.pieces(n,inc):
        gram4=addrow(('four',kind,k),gram4,len(g))
    for mode,i,j,co,poly,h in verify3.specs(d):
        spec=str(co)+str(poly)
        for bi,(kind,g,rows) in enumerate(blocks(h,mode in 'RLH')):
            if h>=10:
                key=(h,len(poly),mode,i,j if mode in 'BR' else 0,kind,(0,) if len(g)==1 else ('det' if len(g)>2 else '2',))
            else:key=(h,spec,mode)
            gram=addrow(key,gram,len(rows)*len(poly))
    assert not len(gram) and not len(gram4)
    for k,j in stats.items():
        if j[3]>1.e-5:print(k,*[round(x,6) for x in j])
if __name__=='__main__':survey(sys.argv[1])
