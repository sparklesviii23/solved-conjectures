from verifyq import *
import numpy as np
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
        gram4=addrow(('four',kind),gram4,len(g))
    for mode,i,j,co,poly,h in verify3.specs(d):
        for kind,g,rows in blocks(h,mode in 'RLH'):
            gram=addrow((h,len(poly),mode),gram,len(rows)*len(poly))
    assert not len(gram) and not len(gram4)
    for k,j in stats.items():print(k,*[round(x,7) for x in j])
if __name__=='__main__':survey(sys.argv[1])
