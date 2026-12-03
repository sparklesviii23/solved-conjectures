"""Rational certificates for Mixed-bridge.md. Standard library only."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from math import comb, prod
from pathlib import Path
import json
import sys
import zipfile

if not __debug__:
    raise RuntimeError("Assertions must be enabled")

def load(name):
    if zipfile.is_zipfile(sys.argv[0]):
        with zipfile.ZipFile(sys.argv[0]) as archive:
            return json.loads(archive.read(name))
    return json.loads(Path(__file__).with_name(name).read_text())

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def outer(a,b):
    return [[x*y for y in b] for x in a]

def eye():
    return [[Q(i==j) for j in range(3)] for i in range(3)]

def cross(a,b):
    return [a[(j+1)%3]*b[(j+2)%3]-a[(j+2)%3]*b[(j+1)%3] for j in range(3)]

def check_tuple(rows,cert):
    costs=[]; traces=[]; total=eye()
    for row in rows:
        f=list(map(Q,row['frame'])); c=dot(f,f)
        if 'projected_cost_seed' in row:
            D=[[Q(v,row['seed_scale']) for v in r] for r in row['projected_cost_seed']]
            P=[[Q(i==j)-f[i]*f[j]/c for j in range(3)] for i in range(3)]
            A=[[sum(P[i][k]*D[k][l]*P[l][j] for k in range(3) for l in range(3)) for j in range(3)] for i in range(3)]
            s=sum(A[j][j] for j in range(3))
            assert all(A[i][j]==A[j][i] for i in range(3) for j in range(3))
            assert s>0 and all(dot(r,f)==0 for r in A)
            sq=sum(dot(r,r) for r in A)
            assert s*s/2<=sq<s*s
            for i in range(3):
                for j in range(3):total[i][j]-=f[i]*f[j]
            costs.append(A);traces.append(s)
            continue
        q=cross(f,row['axis'])
        norm=dot(q,q); a=Q(row['alpha']); s=Q(row['trace'])
        assert c>0 and norm>0 and 0<a<1 and s>0 and dot(q,f)==0
        A=eye()
        for i in range(3):
            for j in range(3):
                total[i][j]-=f[i]*f[j]
                A[i][j]=s*((1-a)*(A[i][j]-f[i]*f[j]/c)/2+a*q[i]*q[j]/norm)
        costs.append(A);traces.append(s)
    assert not any(map(any,total))
    if 'polar_reflections' in cert:check_polar(rows,costs,traces,cert['polar_reflections'])
    S,reflect=cert['basis']
    cols=eye()
    for n in reflect:
        cols=[[v-2*dot(n,col)*w/dot(n,n) for v,w in zip(col,n)] for col in cols]
    assert [[dot(u,v) for u in cols] for v in cols]==eye()
    value=1-3*sum(dot(col,[dot(row,col) for row in costs[i]]) for col,i in zip(cols,S))/sum(traces[i] for i in S)
    assert value>Q(cert['lo'])
    scale=cert['dual_scale'];assert len(cert['duals'])==comb(len(rows)+2,3)
    for S,(tri,t) in zip(combinations_with_replacement(range(len(rows)),3),cert['duals']):
        Y=eye()
        for (i,j),x in zip(combinations_with_replacement(range(3),2),tri):
            Y[i][j]=Y[j][i]=Q(x,scale)
        for i,ti in zip(S,t):
            B=[[costs[i][j][k]-Y[j][k]-Q(ti,scale)*(j==k) for k in range(3)] for j in range(3)]
            assert B[0][0]>0 and B[0][0]*B[1][1]>B[0][1]**2 and dot(B[0],cross(B[1],B[2]))>0
        roof=sum(Y[j][j] for j in range(3))+Q(sum(t),scale)
        assert 1-3*roof/sum(traces[i] for i in S)<Q(cert['hi'])
    print('Tuple with',len(rows),'labels, true visibility in',cert['lo'],cert['hi'])

def check_polar(rows,costs,traces,reflections):
    from verify_directional import Interval
    frame=[list(map(Q,row['frame'])) for row in rows]
    weights=[dot(f,f) for f in frame]
    k=Q(1+2*Q(757,1000),3); threshold=(Interval(k)/(1-k)).sqrt()
    scales=[]
    for c in weights:
        bracket=threshold-1/Interval(2*(1-c)).sqrt() if c<1 else Interval(0)
        t=Interval(max(0,bracket.lo),max(0,bracket.hi))
        scales.append(((Q(1,100000)+(1-Q(659,1000)*c)*t*t)/c).sqrt())
    total_cost=mass=error=0
    for labels,rr in zip(combinations(range(len(rows)),3),reflections,strict=True):
        f=[frame[i] for i in labels]
        prob=dot(f[0],cross(f[1],f[2]))**2
        mass+=prob
        if not prob:continue
        cols=eye()
        for n in rr:
            cols=[[v-2*dot(n,col)*w/dot(n,n) for v,w in zip(col,n)] for col in cols]
        assert [[dot(u,v) for u in cols] for v in cols]==eye()
        B=[[dot(col,frame[j])*scales[j] for j in labels] for col in cols]
        H=[[(B[i][j].lo+B[i][j].hi+B[j][i].lo+B[j][i].hi)/4 for j in range(3)] for i in range(3)]
        energies=sum(traces[j] for j in labels)
        total_cost+=prob*sum(dot(u,[dot(r,u) for r in costs[j]]) for u,j in zip(cols,labels))
        residual=Interval(sum(max(abs(B[i][j].lo-H[i][j]),abs(B[i][j].hi-H[i][j]))**2 for i in range(3) for j in range(3))).sqrt().hi
        delta=Q(1)
        while delta>Q(1,10**10):
            M=[[H[i][j]-delta*(i==j) for j in range(3)] for i in range(3)]
            if M[0][0]>0 and M[0][0]*M[1][1]>M[0][1]**2 and dot(M[0],cross(M[1],M[2]))>0:break
            delta/=10
        loss=min(Q(1),4*residual/delta) if delta>Q(1,10**10) else Q(1)
        error+=prob*energies*loss
    assert mass==1
    denom=dot(traces,weights)
    lower=1-3*(total_cost+error)/denom;upper=1-3*(total_cost-error)/denom
    target=Q(811,1000)
    assert upper<target
    for i in range(len(rows)):
        for j in range(len(rows)):
            if i==j:continue
            shift=traces[i]-(1-target)*(2*traces[i]+traces[j])/3
            M=[[costs[j][k][l]-costs[i][k][l]+shift*(k==l) for l in range(3)] for k in range(3)]
            assert M[0][0]>0 and M[0][0]*M[1][1]>M[0][1]**2 and dot(M[0],cross(M[1],M[2]))>0
    assert Q(80,100)<lower
    print('Optimized tuple: weighted-polar expectation and all binary patterns have envelope in (.80,.811).')

def positive_polynomial(evaluate,degree,left,right):
    # Interpolate Bernstein coefficients exactly and subdivide as needed.
    def check(l,r,depth):
        M=[]
        for j in range(degree+1):
            z=Q(j,degree)
            M.append([comb(degree,i)*z**i*(1-z)**(degree-i) for i in range(degree+1)]+[evaluate(l+(r-l)*z)])
        for i in range(degree+1):
            k=next(k for k in range(i,degree+1) if M[k][i])
            M[k],M[i]=M[i],M[k];M[i]=[v/M[i][i] for v in M[i]]
            for k in range(degree+1):
                if k!=i:
                    v=M[k][i];M[k]=[a-v*b for a,b in zip(M[k],M[i])]
        if all(row[-1]>0 for row in M):return
        assert depth<24
        mid=(l+r)/2
        check(l,mid,depth+1);check(mid,r,depth+1)
    check(Q(left),Q(right),0)

def repeat_gain():
    results={}
    for d,coef,sc,m,j,R,K,margin in (
        (3,[-40946496,70214677,189689399,101126280,-78164657,-36529895,3101932],9985,'18.9',90,'7.12','.039163','.013796'),
        (4,[-32327674,54527537,156613169,83124848,-61567614,-28609282,2391429],9994,'16.6',76,'6.12','.014710','.005708')):
        a,b,c,e,f,g,L=[Q(x*sc,10**12) for x in coef]
        m,j=Q(m)/1000,Q(j)/1000;R,K,margin=map(Q,(R,K,margin))
        singleton={3:Q(4,10000),4:Q(12,100000)}[d]
        def minors(x):
            h=Q(1,3)+a*(1+2*x-Q(3,d))+b*(x-Q(1,d*d))
            A=2*(c+f)/3+2*L*x
            B=(-2*c+4*e-2*f*x+4*g*x)/3-2*L
            C=-2*(e+g)/3
            tr=A+B+2*C*x
            J=2*h+tr/3-m-j*x
            det=(1-x)*(A*B-C*C*x)
            S=h-tr/3-singleton
            return J,2*J-tr,J*J-J*tr+det,S,2*S+tr,S*S+S*tr+det
        for i,degree in enumerate([1,1,3,1,1,3]):
            positive_polynomial(lambda x:minors(x)[i],degree,0,1)
        h=Q(1,3)+a*(3-Q(3,d))+b*(1-Q(1,d*d))
        u=3*(h-m-j)/d**4;z=3*(m+j/d)/d**2
        for s in [1,R]:
            positive_polynomial(lambda x:s*(u*x**3+z*x*x-margin*x)-K*(x-1),3,0,d)
        w=2*c/d+(-4*e+2*f+6*L)/d**2
        if d==4:w+=3*(Q(1,3)-3*a/4-b/16)/32
        margin+=3*singleton*(1-Q(1,d))**2/(d*d-1)
        v=w/(1-margin)
        assert (R+d-1)*(1-v)>=d
        results[d]=v
        print('Unrestricted dimension',d, 'visibility',v)
    return results

def geometry():
    for d,expect in [(3,Q(1,2)),(4,Q(7,12))]:
        t=Q(1,d)+Q((d-2)**2,d*(d-1))
        assert t==expect==Q(d-1,d)**2+Q(1,d*d*(d-1))
        assert Q(1,d-1)+(Q(d-2,d-1))==1
    assert (1-Q(7,12))*Q(15,14)==Q(25,56)>Q(65,100)**2
    assert Q(3,10**6)*512**2<1
    assert 6*Q(2,3)*Q(1,4)==2*Q(2,3)*Q(3,4)==1
    assert Q(1,3)>Q(1,4)
    assert 2*Q(3,8)**2+Q(1,4)**2==Q(11,32)
    assert 1-Q(3,2)*(1-Q(723,1000))==Q(1169,2000)
    # Homogeneous qutrit intersection, increasing binary and decreasing polar.
    def difference(x):return (1-Q(243,1000)*(1+x))**2-Q(8,7)*(Q(1,6)+x*x/4)
    assert difference(Q(71,100))>0>difference(Q(73,100))
    assert Q(9,8)*(Q(1,6)+Q(71,100)**2/2)>Q(8,7)*(Q(1,6)+Q(73,100)**2/4)

def benchmarks(v):
    from verify_directional import Interval
    import verify_threshold as base
    x=1/Interval(3).sqrt(); h=(1-x*x).sqrt()
    k=4-(1-x);L=2*k-2*h*h
    q=(L-(L*L-4*k*k*x*x).sqrt())/(2*k*k)
    g=(1-x+h/(1-2*q).sqrt())/2
    tetra=1-3*q
    gamma=Q(-4,5)+q*(1+g)
    flag=-(gamma+tetra*g)
    assert flag.lo>0 and (tetra-flag).lo>0 and (tetra+gamma).lo>0
    def cubic(t):
        x=(6*t-1)/4
        return 8*x**3-6*x-1
    lo,hi=Q('0.79312841385727'),Q('0.79312841385728')
    assert cubic(lo)<0<cubic(hi)
    assert Q('.12270152980370')<lo-v[3]<hi-v[3]<Q('.12270152980373')
    e,m,h=[Interval(*pair) for pair in (base.d,base.m,base.h)]
    u=(m+h)/(3-e)
    diff=(4*u*u-1)/3-v[4]
    assert Q('.22138918918667')<diff.lo<=diff.hi<Q('.22138918918671')
    assert 1-Q(3,2)*(1-Q(14402471,19200000))==Q('0.625193046875')

def verify():
    geometry()
    results=repeat_gain()
    benchmarks(results)
    certs=load('mixed_certificates.json')
    data=load('mixed_diagnostics.json')['lowest_sampled']
    for name,cert in certs.items():check_tuple(data[name]['rows'],cert)
    return results
if __name__=='__main__':verify()
