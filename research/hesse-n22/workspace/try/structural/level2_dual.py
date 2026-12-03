"""Dual proposal for the lowest diagnostic; its rational inequalities are replayed separately."""
from level2 import *
import gzip
n=10;N=16;f=frame(n,'flag02');d=4;D=[np.eye(4)*np.vdot(r,r).real/4 for r in f];E=[np.outer(r,r.conj()) for r in f]
perm=np.arange(N).reshape(d,d).T.flatten();flip=lambda X:X[perm,:][:,perm]
ix=[(k*d+l,(k*d+a)*N+a*d+l) for k,l,a in itertools.product(range(d),repeat=3)]
C=sparse.csr_matrix((np.ones(len(ix)),tuple(zip(*ix))),shape=(16,256))
v=cp.Variable();rows=[[] for _ in f];cs=[];Z={};Y=[]
for i,j in itertools.combinations_with_replacement(range(n),2):
    R=cp.Variable((N,N),hermitian=True);cs.append(R>>0);rows[i].append(R);S=flip(R)
    if i==j:cs.append(R==S)
    else:
        rows[j].append(S);z=C@cp.vec(R,order='C')==0;Z[i,j]=z;cs.append(z)
for i in range(n):
    y=sum(rows[i])==np.kron(D[i],np.eye(4))+v*np.kron(E[i]-D[i],np.eye(4));Y.append(y);cs.append(y)
pr=cp.Problem(cp.Maximize(v),cs);pr.solve(solver='SCS',eps=3e-6,max_iters=7000,time_limit_secs=160)
Y=[(y.dual_value+y.dual_value.conj().T)/2 for y in Y];Z={k:z.dual_value.reshape(4,4) for k,z in Z.items()}
lows=[]
for i,j in itertools.combinations_with_replacement(range(n),2):
    if i==j:H=(Y[i]+flip(Y[i]))/2
    else:
        A=np.kron(np.eye(4),Z[i,j])[perm,:]
        H=Y[i]+flip(Y[j])+(A+A.conj().T)/2
    lows.append(np.linalg.eigvalsh(H).min())
L=10**10
def pack(X):return [np.rint(k*L).astype('int64').tolist() for k in [X.real,X.imag]]
data=dict(scale=L,Y=[pack(y) for y in Y],Z=[pack(z) for z in Z.values()],min_eig=min(lows),opt=v.value.item())
(out/'dual_flag02.gz').write_bytes(gzip.compress(json.dumps(data).encode(),mtime=0))
print(v.value,min(lows),flush=True)
