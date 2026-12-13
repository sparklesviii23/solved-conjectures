from search import *
from check import rule
import gzip,json
def recipes():
    with gzip.open('../qutrit-path-measurements/cert.json.gz','rt') as f:d=json.load(f)
    items={tuple(z) for k in ['end','mid'] for t in d[k] for z in t if type(z)==list}
    return sorted(items)
def get(z,rot,rev):
    a=rule(tuple(z))
    p,q=np.array(a[1:4],float),np.array(a[4:7],float)
    D=np.array([p,q,1-p-q])
    L=np.array([a[7],a[8],0],float)
    if rev:
        D=D[[1,0,2],::-1]
        L=L[[1,0,2]]
    return extract(np.roll(D,(rot,rot),axis=(0,1))[None],np.roll(L,rot)[None])[0]
def pathcol():
    return np.vstack([get(z,rot,rev) for z in recipes() for rot in range(3) for rev in range(2)])
if __name__=="__main__":
    C=np.vstack([pathcol(),random(360),sym(32),library(11)])
    for x,f in [([0,0,.46834],[.035714,.018988,.686118]),([0,0,.46834],[.0035,.00189,.686118]),([.005474,.463587,.010148],[.057473,.679156,.106556])]:
        print(x,tryone(C,x,f))
