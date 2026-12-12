from algebra import *
import numpy as np
from scipy import sparse
import scipy.linalg as la
from time import perf_counter as now
from search import matrix, selection
def basis(c,D,limits,pdeg=2,extra=2,alpha=1/12):
    ratio={(a,b):l/h for a,(l,_) in enumerate(limits) for b,(_,h) in enumerate(limits)}
    t0=now()
    t=[];cols=[];s=[];keys=[]
    for f,Y in forms(c,pdeg,extra):
        t.append(f)
        cols.append(dict(expand((blank()[0],Y))))
    for f,k,U in gramcols(c,D,ratio,alpha):
        s.append(k);keys.append(f);cols+=U
    M,ids=matrix(cols)
    print(c,D,'shape',M.shape,len(s),max(s),M.nnz,'time',round(now()-t0,3),flush=True)
    r=selection(M)
    print('rank',len(r),'time',round(now()-t0,3),flush=True)
    return M,t,s,keys,r
if __name__=='__main__':
    for D in map(int,sys.argv[1:]):
        for c in [(0,0,0),(0,0,1)]:
            basis(c,D,[(.4,.85),(.85,4)])
