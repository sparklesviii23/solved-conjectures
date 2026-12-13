from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from dual import *
@lru_cache(maxsize=None)
def twice_inner(a,b,c,d):
    # 2 Re((a+w b)^*(c+w d)).
    return total((mul(a,add(c,add(c,neg(d)))),mul(b,add(d,add(d,neg(c))))))
def check():
    C,E,R,D=tables()
    dist,r=distributions()
    sq=[4,1,4,12]*6
    tt=[2,1,0,0]*6
    eta=F(7,80)**2
    unit=10**14
    den=((2*r)*D*D).real()
    for S,w in dist.items():
        H=[[Z for j in range(i+1)]for i in range(24)]
        for t,c in w.items():
            for row in E[t]:
                pairs=[(4*S.index(i)+j,z)for i,V in row.items()for j,z in enumerate(V)]
                for i,u in pairs:
                    for j,v in pairs:
                        if i>=j:
                            a=twice_inner(u.x,u.y,v.x,v.y)
                            H[i][j]=add(H[i][j],mul(a,c))
        # For complementary B, ||B G||_F=||B G u|| with P=[u].
        K=[[0 for j in range(i+1)]for i in range(24)]
        for t,i in enumerate(S):
            M=matrix(lambda a,b:sum(A(h)*R[J][i][a][b]for J,h in w.items()if i in J))
            h=mm(mm(Q[i],M),P[i])
            g=matrix(lambda a,b:h[a][b]+h[b][a].bar())
            V=mm(g,g)
            for k,Ek in enumerate(cost[i]):
                for l in range(k+1):
                    C0=inner(mm(Ek,cost[i][l]),V)
                    x=(C0+C0.bar()).real()
                    K[4*t+k][4*t+l]=rounded(x,(32*(r**2)*D*D).real(),unit)
        B=[];W=[]
        for i,row in enumerate(H):
            L=[];J=[]
            for j,t in enumerate(row):
                correction=F(tt[i]*tt[j],100)-int(i==j)*sq[i]*eta
                a=correction*unit
                assert a.denominator==1
                f=rounded(t,den,unit)
                L.append(f+int(a)-24*(i==j))
                J.append(49*f-100*K[i][j]+unit*tt[i]*tt[j]*5-24*149*(i==j))
            B.append(L);W.append(J)
        assert inertia(B)==(24,0)
        assert inertia(W)==(24,0)
    print("supports",len(dist),"rank-23 stationarity bound",eta)
    print("squared coupling ratio at most 49/100")
    print("PASS")
if __name__=="__main__":check()
