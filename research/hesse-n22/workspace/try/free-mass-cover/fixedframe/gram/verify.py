"""Exact best-single-triple cap for the ten-coefficient Gram conditional family."""
from fractions import Fraction as F
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
if HERE.is_dir():
    sys.path.insert(0,str(HERE.parents[2]/"joint-certificates"/"qutrit-moments"))
from ceiling import rayleigh,solve
from check import parameters,STAR


def direct_hesse(loss,v,reassigned):
    """Independent evaluation in Q(omega) of all ten normalized objective coefficients."""
    from itertools import combinations
    zero=(F(0),F(0))
    one=(F(1),F(0))
    def add(x,y):
        return x[0]+y[0],x[1]+y[1]
    def scale(c,x):
        return c*x[0],c*x[1]
    def bar(x):
        return x[0]-x[1],-x[1]
    def times(x,y):
        a,b=x;c,d=y
        return a*c-b*d,a*d+b*c-b*d
    def mm(f):
        return [[f(i,j) for j in range(3)] for i in range(3)]
    I=mm(lambda i,j:one if i==j else zero)
    def total(arr):
        z=zero
        for a in arr:z=add(z,a)
        return z
    def mult(x,y):
        return mm(lambda i,j:total(times(x[i][k],y[k][j]) for k in range(3)))
    def lin(*parts):
        return mm(lambda i,j:total(scale(c,a[i][j]) for c,a in parts))
    def tr(x):
        return total(x[i][i] for i in range(3))
    def real(z):
        return z[0]-z[1]/2
    def hermtrace(x):
        a,b=tr(x)
        assert b==0
        return a
    def traceless(x):
        return lin((1,x),(-hermtrace(x)/3,I))
    seed=[0,1,-1];roots=[one,(F(0),F(1)),(F(-1),F(-1))]
    p=[]
    for sh in range(3):
        for z in range(3):
            ray=[scale(seed[(j-sh)%3],roots[z*j%3]) for j in range(3)]
            p.append(mm(lambda i,j:scale(F(1,2),times(ray[i],bar(ray[j])))))
    for a,b in combinations(p,2):
        assert hermtrace(mult(a,b))==F(1,4)
    reps={}
    for x,y,z in combinations(p,3):
        r=real(tr(mult(mult(x,y),z)))
        reps.setdefault(r,[]).append((x,y,z))
    assert {r:len(s) for r,s in reps.items()}=={F(1,16):72,F(-1,8):12}
    triple=reps[F(1,16)][0]
    x=F(1,4);r=F(1,16);f=(x-F(1,3))**2
    for k in range(-1,10):
        a,b,c,e,q,g,L,H,J,K=[F(i==k) for i in range(10)]
        h=F(1,3)+a*(3*x-1)+b*(r-F(1,9))+3*H*f
        raw=[]
        for j in range(3):
            X,Y,Z=triple[j:]+triple[:j]
            raw.append(lin((c+q*x,X),(e,mult(Y,Z)),(e,mult(Z,Y)),
                           (g,mult(mult(Y,X),Z)),(g,mult(mult(Z,X),Y))))
        X,Y,Z=triple
        mean=lin(*[(F(1,3),b0) for b0 in raw])
        corr=traceless(lin((1,raw[0]),(-1,mean),(2*L*x+J*f+2*K*f,X),
                           (-L*x-J*f/2-K*f,Y),(-L*x-J*f/2-K*f,Z)))
        d=hermtrace(mult(X,corr))-2*v*h
        assert d==-2*v/3+(loss[k] if k>=0 else 0)

    # A conditional slot may be reassigned to any Hesse label after knowing
    # the input triple. Compute all objectives with precontracted trace tables.
    pairs=[[mult(X,Y) for Y in p] for X in p]
    def prod_trace(a,b):
        return total(times(a[i][j],b[j][i]) for i in range(3) for j in range(3))
    def objectives(ids,t):
        lin=[real(tr(pairs[t][i])) for i in ids]
        tr3=[];tr4=[]
        for slot in range(3):
            i,j,k=ids[slot:]+ids[:slot]
            tr3.append(2*real(prod_trace(pairs[t][j],p[k])))
            tr4.append(2*real(prod_trace(pairs[t][j],pairs[i][k])))
        for slot in range(3):
            li,tt,uu=[a0[slot]-sum(a0)/3 for a0 in (lin,tr3,tr4)]
            yield (-2*v*(3*x-1),-2*v*(r-F(1,9)),li,tt,x*li,uu,
                   3*x*li,-6*v*f,3*f*li/2,3*f*li)
    actual=set()
    for tri in reps[F(1,16)]:
        ids=tuple(p.index(Y) for Y in tri)
        for t in range(9):
            actual.update(objectives(ids,t))
    proved=set()
    for entry in reassigned:
        ids,slot,t=entry["representative"]
        obj=tuple(objectives(tuple(ids),t))[slot]
        cuts=[]
        for test in entry["tests"]:
            family,time,ray,sign,axis=test
            assert family==0 and 0<=time<=1000 and sign in (0,1) and min(ray)>=0 and any(ray) and any(axis)
            assert rayleigh(test,[F(0)]*10)==F(1,3)
            cuts.append([F(1,3)-rayleigh(test,[F(i==j) for i in range(10)]) for j in range(10)])
        assert len(cuts)==10
        multipliers=solve(list(map(list,zip(*cuts))),list(obj))
        assert min(multipliers)>0 and sum(multipliers)/3-2*v/3 < -F(1,10000)
        assert tuple(sum(w*row[k] for w,row in zip(multipliers,cuts)) for k in range(10))==obj
        proved.add(obj)
    assert proved==actual and len(actual)==6
    # A Hesse ray outside the span of a dependent triple splits evenly
    # between that plane and its normal. Check the Gram determinant formula.
    for tri in reps[-F(1,8)]:
        i,j,k=map(p.index,tri)
        for label in range(9):
            if label in (i,j,k):continue
            rr=real(prod_trace(pairs[i][j],p[label]))
            assert (1-3*x+2*rr)/(1-x)==F(1,2)
    print("All 1944 reassignments of independent-triple slots give six exact dual objectives, each strictly failing at .77.")

    # At Hesse determinant reweighting keeps precisely the 72 independent
    # triples. Their aggregate is an exactly isotropic noisy measurement.
    a,b,c,e,q,g,L,H,J,K=parameters(STAR)[:10]
    h=F(1,3)+a*(3*x-1)+b*(r-F(1,9))+3*H*f
    out=[lin((0,I)) for _ in p]
    for tri in reps[F(1,16)]:
        raw=[]
        for j in range(3):
            X,Y,Z=tri[j:]+tri[:j]
            raw.append(lin((c+q*x,X),(e,mult(Y,Z)),(e,mult(Z,Y)),
                         (g,mult(mult(Y,X),Z)),(g,mult(mult(Z,X),Y))))
        mean=lin(*[(F(1,3),b0) for b0 in raw])
        for j in range(3):
            X,Y,Z=tri[j:]+tri[:j];i=p.index(X)
            corr=traceless(lin((1,raw[j]),(-1,mean),(2*L*x+J*f+2*K*f,X),
                           (-L*x-J*f/2-K*f,Y),(-L*x-J*f/2-K*f,Z)))
            effect=lin((h,I),(1,corr))
            assert hermtrace(effect)==3*h and all(real(effect[k][k])>=0 for k in range(3))
            for t,u in combinations(range(3),2):
                assert real(add(times(effect[t][t],effect[u][u]),scale(-1,times(effect[t][u],effect[u][t]))))>=0
            det=hermtrace(lin((F(1,3),mult(mult(effect,effect),effect)),(-hermtrace(effect)/2,mult(effect,effect)),(hermtrace(effect)**2/6,effect)))
            assert det>=0
            out[i]=lin((1,out[i]),(1,effect))
    vis=F(44460553965429,58098592407494)
    for i,z in enumerate(out):
        assert lin((1/(72*3*h),z))==lin((vis/3,p[i]),((1-vis)/9,I))
    assert vis*(1-3*F(815,10000)**2)>F(3,4)
    print("Determinant-weighted STAR yields the full exact Hesse POVM at its .76526+ visibility and radius .0815 for independent kernels at .75.")


def run(data,reassigned):
    v=F(data["v"])
    assert v==F(77,100)
    x=F(1,4)
    r=F(1,16)
    f=(x-F(1,3))**2
    loss=[-2*v*(3*x-1),-2*v*(r-F(1,9)),2*(1-x)/3,4*(r-x)/3,
          2*x*(1-x)/3,4*(x*x-r)/3,2*x*(1-x),-6*v*f,f*(1-x),2*f*(1-x)]
    direct_hesse(loss,v,reassigned)
    zero=[F(0)]*10
    rows=[]
    const=[]
    for test in data["tests"]:
        family,t,ray,sign,axis=test
        assert family==0 and 0<=t<=1000 and sign in (0,1)
        assert all(k>=0 for k in ray) and any(ray) and any(axis)
        b=rayleigh(test,zero)
        assert b==F(1,3)
        const.append(b)
        rows.append([b-rayleigh(test,[F(i==j) for i in range(10)]) for j in range(10)])
    assert len(rows)==10
    multipliers=solve(list(map(list,zip(*rows))),loss)
    assert min(multipliers)>0
    assert all(sum(l*c[i] for l,c in zip(multipliers,rows))==z for i,z in enumerate(loss))
    deficit=sum(w*b for w,b in zip(multipliers,const))-2*v/3
    assert deficit < -F(52,100000)
    a,b,c,e,k,g,L,H,J,K=parameters(STAR)[:10]
    h=F(1,3)+a*(3*x-1)+b*(r-F(1,9))+3*H*f
    gain=2*(1-x)*c/3+4*(r-x)*e/3+2*x*(1-x)*k/3+4*(x*x-r)*g/3+2*x*(1-x)*L+f*(1-x)*J+2*f*(1-x)*K
    assert h>0 and gain/(2*h)==F(44460553965429,58098592407494)
    print("Every globally positive ten-coefficient Gram conditional rule fails at 77/100 even on its best individual Hesse triple.")
    print("Ten positive exact dual weights verified, independent-triple unnormalized deficit below -52/100000.")
    print("The archived admissible row attains 44460553965429/58098592407494 on that individual Hesse triple.")


if __name__=="__main__":
    assert __debug__
    run(json.loads((HERE/"cuts.json").read_text()),json.loads((HERE/"reassign_cuts.json").read_text()))
