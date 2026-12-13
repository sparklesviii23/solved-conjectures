from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import shape as S
import locate as A
assert __debug__
def norm(M,W):
    assert len(W)==18
    D=[]
    for q,y in zip(W,[M[i][j][k]for k in range(2)for i in range(3)for j in range(3)]):
        D.append(max(abs(y.a*S.unit-q*A.L),abs(y.b*S.unit-q*A.L)))
    p=max(sum(D[u*3+v+o]for o in (0,9)for u in range(3))for v in range(3))
    q=max(sum(D[u*3+v+o]for o in (0,9)for v in range(3))for u in range(3))
    return S.Q(max(p,q),S.unit*A.L)
def run():
    base=Path(__file__).resolve().parent.parent/'qutrit-adaptive-filter-triples'
    with A.ZipFile(base/"rows.npz")as f:rows=A.load(f,"rows")
    data=S.json.loads(Path("shape.json").read_text())
    worst=0
    for d in data:
        row=rows[d["row"]]
        R=A.ambient(row,[0]*12)[-1]
        eps=norm(R,d["R"])
        for j in range(3):
            # Recover the projector by setting just one weight to one.
            X=A.ambient((*row[:5],*(int(k==j) for k in range(3))),[0]*12)[-1]
            P=[[A.add(A.real(A.I if i==k else A.Z),A.neg(X[i][k]))for k in range(3)]for i in range(3)]
            eps=max(eps,norm(P,d["P"][j]))
        assert eps<S.entry(d["delta"])
        worst=max(eps,worst)
    assert worst<S.Q(1,10**7)
    print("centers",len(data),"operator norm reconstruction error at most",worst)
    print("PASS")
if __name__=="__main__":run()
