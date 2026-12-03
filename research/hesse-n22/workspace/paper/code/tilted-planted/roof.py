"""Numerical QCQP dual proposal using row/column unitarity and pivot profiles."""
from frames import *
import cvxpy as cp
from itertools import product,permutations
def canonical(lab,h):
    # Full tetrahedral permutations on opposite block; on own block fix pivot.
    # Use A4 on both; independent odd permutations need not be unitary.
    def even(p):return sum(a>b for i,a in enumerate(p) for b in p[i+1:])%2==0
    def orbit(part,group):
        return min(tuple(g[x] if x>=0 else -1 for x in part) for g in group)
    gg=[x for x in permutations(range(4)) if even(x)]
    ret=[]
    for head in permutations(lab[1:1+h]):
        for tail in permutations(lab[1+h:]):
            v=(lab[0],)+head+tail
            u=orbit([j if j<4 else -1 for j in v],[g for g in gg if g[0]==0])
            w=orbit([j-4 if j>=4 else -1 for j in v],gg)
            ret.append(tuple(i if i>=0 else j+4 for i,j in zip(u,w)))
    return min(ret)
def inputs():
    f=readframe('sicsic');r=f*np.sqrt(2)
    D=np.array([np.diag([1,1,0,0])]*4+[np.diag([0,0,1,1])]*4)
    a=.6180061642;return a*(D-r[:,:,None]*r[:,None,:].conj())+(1-a)/2*(np.eye(4)-D)
def program(h):
    A=cp.Parameter((16,16),hermitian=True)
    T=cp.Variable((4,4),hermitian=True);Y=cp.Variable((4,4),hermitian=True)
    # Row-major vectorization. Pivot is first coordinate.
    J=np.eye(16)[:,[0,1,*range(4,16)]];J[:4,1]=np.r_[0,np.ones(h),np.zeros(3-h)]
    if h==0:J=np.eye(16)
    K=A-cp.kron(Y,np.eye(4))-cp.kron(np.eye(4),T)
    prob=cp.Problem(cp.Maximize(cp.real(cp.trace(Y)+cp.trace(T))),[J.T@K@J>>0,cp.trace(T)==0])
    return A,T,Y,prob
def run():
    from scipy.linalg import block_diag
    A=inputs()
    for h in (1,2,3):
        C,T,Y,prob=program(h)
        for lab in [(0,1,4,5),(4,5,0,1),(0,4,5,6),(1,2,4,5),(4,0,1,2)]:
            C.value=block_diag(*A[list(lab)]).reshape(4,4,4,4).transpose(1,0,3,2).reshape(16,16)
            prob.solve(solver='CLARABEL',max_threads=1)
            print(h,lab,prob.value,flush=True)
if __name__=='__main__':run()

def generate():
    from scipy.linalg import block_diag
    A=inputs();data={};scale=10**8
    def enc(M):
        M=(M+M.conj().T)/2
        return np.stack((np.rint(M.real*scale),np.rint(M.imag*scale)),-1).astype(int).tolist()
    for h in (0,1,2,3):
        if h==0:
            x=1/np.sqrt(3);u=np.sqrt((1+x)/2);v=np.sqrt((1-x)/2)
            c=.8863313742217339;a=c/((1+2*u*u)*c-2*u*v)
            r=readframe('sicsic')*np.sqrt(2);D=np.array([np.diag([1,1,0,0])]*4+[np.diag([0,0,1,1])]*4)
            A=a*(D-r[:,:,None]*r[:,None,:].conj())+(1-a)/2*(np.eye(4)-D)
        else:A=inputs()
        C,T,Y,prob=program(h)
        # Iterate canonical group representatives by extending prefix orbits.
        gg=[g for g in permutations(range(4)) if sum(a>b for i,a in enumerate(g) for b in g[i+1:])%2==0]
        states={((),())}
        labels=[()]
        for _ in range(4):
            keep=set()
            for lab in labels:
                for j in range(8):
                    v=lab+(j,)
                    own=min(tuple(g[a] if a<4 else -1 for a in v) for g in gg if g[0]==0)
                    opp=min(tuple(g[a-4]+4 if a>=4 else -1 for a in v) for g in gg)
                    keep.add(tuple(max(a,b) for a,b in zip(own,opp)))
            labels=keep
        labs=sorted({canonical(v,h) for v in labels});mins=1
        for lab in labs:
            C.value=block_diag(*A[list(lab)]).reshape(4,4,4,4).transpose(1,0,3,2).reshape(16,16)
            prob.solve(solver='CLARABEL',max_threads=1)
            mins=min(mins,prob.value)
            data[str(h)+''.join(map(str,lab))]=[enc(T.value),enc(Y.value)]
        print(h,len(labs),mins,flush=True)
    (p/'roof.gz').write_bytes(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0))
