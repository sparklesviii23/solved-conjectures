"""Exclusion of ten balls of six-contact geometries for every choice of costs."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'qutrit-adaptive-filter-triples'))
from cert import *
from itertools import permutations
assert __debug__
def entry(a):
    assert type(a)==int
    return Q(a,unit)
def runone(d):
    delta=entry(d["delta"])
    assert Q(1,10**6)<delta<Q(1,10000)
    P=list(map(fromlist,d["P"]));R=fromlist(d["R"])
    assert len(P)==3 and R==adj(R) and all(t==adj(t)for t in P)
    D=[mul(I,0)for i in range(3)]
    weights=0
    for z in d["cuts"]:
        i,j,k=(z[h]for h in ('i','j','k'))
        assert all(type(h)==int and h in range(3)for h in (i,j,k))
        W=Q(83,100)if i==j else Q(199,250)
        g=(W-V)/(3*W)
        assert 0<g<Q(1,50)
        w=entry(z["weight"]);assert w>0
        weights+=w
        theta=entry(z["theta"]);assert 0<theta<=2
        F=fromlist(z["F"]);T=fromlist(z["T"])
        B=fromlist([z["b"][l]*int(i==j)for l in (0,1)for i in range(3)for j in range(3)])
        X=add(T,I,-1)
        pd(add(mul(I,g),prod(adj(X),X),-1))
        pd(add(mul(I,Q(3,2)),prod(adj(T),T),-1))
        U=add(T,B,-1)
        H=add(prod(adj(U),U),prod(adj(T),T),-g)
        bound(H,1)
        G=add(add(I,F,-1),prod(prod(T,R),adj(T)),-theta)
        pd(F)
        pd(add(G,I,-3*delta))
        D[i]=add(D[i],add(F,I,-g*tr(F)),w)
        D[j]=add(D[j],add(G,I,-g*tr(G)),w)
        D[k]=add(D[k],I,w*theta*ct(R,H)/cap)
    assert 0<weights<=Q(101,100)
    assert len(d["Y"])==6
    for (i,j),q in zip(permutations(range(3),2),d["Y"]):
        Y=fromlist(q)
        pd(Y)
        D[i]=add(D[i],add(Y,I,-alpha*tr(Y)))
        D[j]=add(D[j],add(Y,I,-(V+alpha)*tr(Y)),-1)
    for p,A in zip(P,D):
        bound(A,2)
        U=add(I,p,-1)
        H=add(prod(prod(U,A),U),p,-1)
        pd(add(mul(H,-1),I,-15*delta))
    return delta
def main():
    data=json.loads(Path("shape.json").read_text())
    assert [t['row']for t in data]==[0,1,2,3,6,9,10,11,13,14]
    for d in data:
        print("row",d["row"],"filters",len(d["cuts"]),"radius",runone(d))
    print("verified",len(data),"neighborhoods",sum(len(t["cuts"])for t in data),"filters")
    print("PASS")
if __name__=="__main__":main()
