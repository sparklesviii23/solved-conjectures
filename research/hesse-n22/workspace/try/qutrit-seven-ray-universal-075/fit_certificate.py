"""Fit rational ternary blocks to a six-ray Hesse configuration."""
from seeds import ROOT, np, json
from lock import Lock,B
from itertools import combinations,permutations
from math import sqrt
def encode(A):
    return [int(round(float(x)*10**9)) for x in [A[0,0].real,A[1,1].real,*[v for i,j in combinations(range(3),2) for v in (A[i,j].real,A[i,j].imag/sqrt(3))]]]
def blocks(r,v):
    n=len(r);lk=Lock(n);lk.prepare(r)
    sol=lk.solve((1-v)/3);x=sol.x
    assert min(v[0] for v in lk.stats(x))>1e-4
    out=[]
    def add(T,m,A,C):
        if m<1e-8:return
        minimum=min(np.linalg.eigvalsh(M).min() for M in (A,C,np.eye(3)-A-C))
        mix=max(.00001,(.00001-minimum)/(1/3-minimum)) if minimum<.00001 else .00001
        mixed=[(1-mix)*M+mix*np.eye(3)/3 for M in (A,C)]
        out.append([list(T),round(m*10**10),*[encode(M) for M in mixed]])
    Ts=list(combinations(range(n),3))
    for i,T in enumerate(Ts):
        v=x[17*i:17*i+17];m=v[0]
        if m>1e-8:
            A,C=[np.eye(3)/3+np.einsum('k,kij->ij',v[j:j+8],B[1:])/m for j in (1,9)]
            add(T,m,A,C)
    off=17*len(Ts); pairs=list(permutations(range(n),2))
    for i,(l,k) in enumerate(pairs):
        v=x[off+9*i:off+9*i+9];m=v[0]
        if m>1e-8:
            A=np.eye(3)/3+np.einsum('k,kij->ij',v[1:],B[1:])/m
            add((l,k,k),m,A,(np.eye(3)-A)/2)
    for i,m in enumerate(x[off+9*len(pairs):off+9*len(pairs)+n]):
        add((i,i,i),m,np.eye(3)/3,np.eye(3)/3)
    return out
def fit():
    w=np.exp(2j*np.pi/3);r=np.array([[1,w**j,0] for j in range(3)]+[[1,0,w**j] for j in range(3)])/sqrt(2)
    out=blocks(r,.79)
    (ROOT/'hesse-blocks.json').write_text(json.dumps(out))
if __name__=='__main__':fit()
