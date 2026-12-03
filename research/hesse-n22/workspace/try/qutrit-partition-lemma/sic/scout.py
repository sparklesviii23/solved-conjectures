from itertools import combinations
import numpy as np
triples = np.array(list(combinations(range(9),3)))
masks = np.sum(1<<triples,axis=1)
partitions = np.array([(i,j,k) for i,j in combinations(range(84),2) if (masks[i]&masks[j])==0 for k in np.flatnonzero(masks==(511-masks[i]-masks[j])) if j<k])

def rays(t):
    o=np.exp(2j*np.pi/3)
    return np.array([np.roll([0,1,-np.exp(1j*t)*o**z],x) for x in range(3) for z in range(3)])/np.sqrt(2)

def score(t):
    X=rays(t)[triples]
    s=np.linalg.svd(X,compute_uv=False)
    roof=s.sum(axis=1)**2/3
    det=s.prod(axis=1)**2
    for alpha in (.5,1,2):
        w=det[partitions].prod(axis=1)**alpha
        yield ((w@roof[partitions].sum(axis=1))/w.sum()-3)/6
if __name__=='__main__':
    for t in np.linspace(0,np.pi/9,11):
        print(t,list(score(t)))
