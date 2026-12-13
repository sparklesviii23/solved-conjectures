"""Verify the two bad six-sets and their selection with exact rational arithmetic."""
from pathlib import Path
import sys
from fractions import Fraction as Z
from math import lcm
d=Path(__file__).parent.resolve()
sys.path.insert(0,str(d.parent/"qutrit-six-label-atlas"))
import check as C
from verify import mul,diag,pd,tr,add,sub,permutations,combinations,abs2,json
assert __debug__
def solve(M,ridge):
    n=len(M)
    W=[[M[i][j]+ridge*int(i==j)for j in range(n)]+[Z(1)]for i in range(n)]
    for i in range(n):
        p=W[i][i];assert p>0
        W[i]=[x/p for x in W[i]]
        for j in range(n):
            if j!=i:
                W[j]=[x-W[j][i]*y for x,y in zip(W[j],W[i])]
    return [r[-1]for r in W]
def selection(R,g):
    h=[C.inner(x,x)[0]for x in R]
    G=[[Z(abs2(C.inner(x,y)),h[i]*h[j])for j,y in enumerate(R)]for i,x in enumerate(R)]
    S=[]
    for J in combinations(range(9),6):
        T=[[G[i][j]for j in J]for i in J]
        z=[max(Z(3,50),t)for t in solve(T,Z(3,40))]
        b=sum(z[i]*T[i][j]*z[j]for i in range(6)for j in range(6))/sum(z)**2
        a=sum(map(sum,T))/36
        y=solve(T,Z(0))
        assert min(y)>0
        S.append((b+Z(3,25)*a,1/sum(y),a,list(J)))
    for i in range(3):
        q=sorted(S,key=lambda r:r[i])
        print(["heuristic","true purity","uniform"][i],q[0][-1],"gap >",(q[1][i]-q[0][i])*10**12//1-1,"/10^12")
        assert q[0][-1]==g and q[0][i]<q[1][i]
def matrix(M):
    x,y,z,a,b,c,u,v,w=M
    return [[(x,0),(a,u),(b,v)],[(a,-u),(y,0),(c,w)],[(b,-v),(c,-w),(z,0)]]
def times(U,V):
    return [[tuple(map(sum,zip(*(mul(x,y)for x,y in zip(r,c)))))for c in zip(*V)]for r in U]
def packed(Z):
    assert all(Z[i][j]==(Z[j][i][0],-Z[j][i][1])for i in range(3)for j in range(3))
    return [Z[i][i][0]for i in range(3)]+[Z[i][j][k]for k in range(2)for i,j in combinations(range(3),2)]
def check(R,g,costs,dual,scale):
    alpha=Z(689571954,10**10)
    assert 9-18*alpha>6 and (9-18*alpha)*(3-18*alpha)**2<24
    shifted=[]
    for i,M in zip(g,costs):
        pd(M)
        q=R[i];h=C.inner(q,q)[0]
        Q=[[(h*int(i==j)-x*z-y*w,x*w-y*z)for j,(z,w)in enumerate(q)]for i,(x,y)in enumerate(q)]
        A=[Z(x,h*h)for x in packed(times(times(Q,matrix(M)),Q))]
        assert tr(A)>0
        shifted.append(sub(A,diag(alpha*tr(A))))
    assert len(shifted)==6 and len(dual)==20
    # Use one denominator to verify all strict inequalities, including a quantitative slack.
    margin=Z(19,100000)
    mu=margin*sum(map(tr,shifted))/(1-3*alpha)
    assert sum(map(tr,shifted))>0 and scale>0
    def strict(M):
        assert all((y*D).denominator==1 for y in M)
        pd([int(y*D)for y in M])
    D=lcm(*(x.denominator for m in shifted for x in m),(mu/3).denominator)
    for X in shifted:assert tr(X)>mu
    for i,j in permutations(range(6),2):
        X,Y=shifted[i],shifted[j]
        strict(add(sub(X,Y),diag(tr(Y)-mu)))
    for g3,e in zip(combinations(range(6),3),dual):
        a,b,c,u,k,v,f,w,s,t=e
        Y=[a,b,-a-b,c,k,f,u,v,w]
        for i,beta in zip(g3,(s,t,-s-t)):
            strict(sub(sub(shifted[i],Y),diag(beta+mu/3)))
    print("minimum shifted loss > 19/100000 times sum of six cost traces")
def main():
    scale,witness=json.loads((d/"witness.json").read_text())
    assert set(witness)=={"X01-00874","X01-01981"}
    for key,R,meta in C.atlas():
        if key in witness:
            print(key)
            g,cs,y=witness.pop(key)
            C.shape(R,meta)
            selection(R,g);check(R,g,cs,y,scale)
    assert not witness
    print("PASS")
if __name__=="__main__":main()
