from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import intervals as V
from intervals import F,rat,A,ix,w,O,I,twist,matrix,mm,outer,trace,combine,weighted,positive,comb,json
assert __debug__
def reconstruct(p,i,M):
    h=(O,w,w*w)[i%3]
    D=1+3*p*p
    n=rat(1-3*p*p)+(O+2*w)*rat(2*p)
    v=twist([O,-h*n*rat(1/D),A(0)],i//3)
    P=outer(v)
    Q=matrix(lambda i,j:I[i][j]-rat(F(1,2))*P[i][j])
    # Ambient Q(shift I-M)Q, expressed back in the two spanning vectors.
    a=rat(F(1,3))*(O-((V.T-3)*rat(F(1,6))+rat(p/8-p*p/5)))
    Z=matrix(lambda i,j:a*trace(M)*I[i][j]-M[i][j])
    G=mm(mm(Q,Z),Q)
    B=[twist([rat(D),h*n,A(0)],i//3),twist([A(0),A(0),rat(D)],i//3)]
    def test(j,k):
        return sum(B[j][a].bar()*G[a][b]*B[k][b]for a in ix for b in ix)
    return (test(0,0),test(0,1),test(1,1))
def review(file):
    first=V.original();a=F(0);count=0
    data=json.loads(Path(file).read_text())
    for l,h,U in data:
        b=F(l,h)
        last=V.node(U)
        for i in V.S:
            B=list(V.controls(a,b,first,last,i))
            assert len(B)==8
            for j,(x,y,z) in enumerate(B):
                if a==0 and j==0:
                    assert x.zero()and y.zero()and z.zero()
                else:assert positive(x)and positive(z)and positive(x*z-y*y.bar())
            for s in (F(1,5),F(2,3)):
                M=combine(weighted(first[i],rat(1-s)),weighted(last[i],rat(s)))
                W=reconstruct(a+(b-a)*s,i,M)
                for k,v in enumerate(W):
                    u=sum(rat(comb(7,j)*s**j*(1-s)**(7-j))*r[k]for j,r in enumerate(B))
                    assert (u-v).zero()
                count+=1
        a=b;first=last
    assert a==V.stop
    print("ambient compression identities",count,"all controls strict except first Hesse endpoint")
    # Tube gluing using the chordal distance theorem.
    rho=F(1,25000);p0=F(13,25000)
    assert (F(1,1050)-rho)>0 and (F(1,1050)-rho)**2>3*p0*p0
    assert V.interval(((-V.T+9)*rat(F(1,18))).real())[1]<F(263,1000)**2
    assert p0/8-p0*p0/5>3*(2*F(263,1000)*rho+rho*rho)
    print("tube radius",rho,"seam",p0)
    print("PASS")
if __name__=="__main__":review(sys.argv[1])
