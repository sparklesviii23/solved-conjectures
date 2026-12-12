"""Integer proof by mixtures of ternary projective strategies."""
from runpy import run_path
from pathlib import Path
src=Path(__file__).parent
ops=run_path(str(src/'verify.py'))
for name in "Q mul conj scale plus sub sq checkpd mat diag json".split():
    globals()[name]=ops[name]

def madd(X,Y):return mat(lambda i,j:plus(X[i][j],Y[i][j]))
def msub(X,Y):return mat(lambda i,j:sub(X[i][j],Y[i][j]))
def mmul(X,Y):
    def entry(i,j):
        z=(0,0)
        for k in range(3):z=plus(z,mul(X[i][k],Y[k][j]))
        return z
    return mat(entry)
def eye(t):return mat(lambda i,j:diag(t,i,j))
def square(X):
    assert len(X)==3 and all(len(row)==3 for row in X)
    assert all(len(z)==2 and all(type(e)==int for e in z) for row in X for z in row)
    return [[tuple(x) for x in row] for row in X]
def main(path):
    if not __debug__:raise RuntimeError("Run without -O")
    ops['check'](src/'proof.json')
    W,_=json.loads((src/'proof.json').read_text())
    records=json.loads(path.read_text())
    eff=[eye(0) for _ in range(5)]
    tot=[0]*5
    for t,ids,M,N in records:
        assert type(t)==int and t>0 and len(ids)==3
        M=square(M)
        N=square(N)
        L=msub(eye(t),madd(M,N))
        for j,X in zip(ids,[M,N,L]):
            assert type(j)==int and 0<=j<5
            checkpd(X)
            assert sum(X[i][i][0] for i in range(3))==t
            eff[j]=madd(eff[j],X)
            tot[j]+=t
    assert min(tot)>0
    for i,w in enumerate(W):
        n=sum(sq(v) for v in w)
        proj=mat(lambda j,k:mul(w[j],conj(w[k])))
        Z=msub(eye(n),proj)
        C=mmul(mmul(Z,eff[i]),Z)
        checkpd(msub(eye(11*tot[i]*n*n),mat(lambda j,k:scale(250,C[j][k]))))
    assert 250*eff[4][2][2][0]<11*tot[4]
    assert Q(11,250)<Q(21,100)**2
    assert (Q(21,100)+Q(13,250))**2<(1-Q(79313,100000))/3
    print("PASS",len(records),"ternary strategies at v=217/250")
    print("PASS radius 13/250 at v=79313/100000 for each normal ray and the pure cost")
if __name__=="__main__":
    main(src/'mixture.json')
