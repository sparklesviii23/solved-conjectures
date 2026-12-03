"""Select nonuniform one-body laws by exact recovery and trace-range filters."""
from single_draw import *
from ratio_proof import constants
def law_candidates(v,n):
    w,u,A,B=constants()
    options=[]
    r=random.Random(5382)
    for _ in range(8000):
        k=r.randint(4,7)
        z=F(r.randint(100,600),1000)
        spread=F(r.randint(12,32),100)
        def group(k,total):
            weights=[1+spread*F(r.randint(-100,100),100) for j in range(k)]
            return [x*total/sum(weights) for x in weights]
        pi=group(k,z)+group(9-k,1-z)
        if max(pi)>F(1,3):continue
        M=F(r.randint(200,700),100)
        traces=[M*F(r.randint(87,100),100) for j in range(k)]+[F(r.randint(100,119),100) for j in range(9-k)]
        mean=sum(s*p for p,s in zip(pi,traces));s=[t/mean for t in traces]
        if max(s)>(3/(1-v)-2)*min(s):continue
        mc=3*sum(p*p for p in pi);m1=3*sum(p*p*t for t,p in zip(s,pi))
        ms2=sum(p*t*t for p,t in zip(pi,s));mps2=sum(t*p**3 for p,t in zip(pi,s))
        gap=w-v+u*v*mc+v*(A*mps2+B*m1/3)
        if gap>=0:continue
        # avoid concentration beyond the exact binary diagonal trace cap
        if min(v*(2-3*p)*t for p,t in zip(pi,s))<=1-v:continue
        alpha=F(r.randint(28,83),100)
        # favour positive-slack candidates near moderately concentrated regime
        alphas=[min(F(97,100),max(F(3,100),alpha+F(r.randint(-20,20),100))) for p in pi]
        options.append((abs(float(gap)+.001),[dict(p=p,s=t,g=t*h,q=t*t*(1+h**2)/2) for p,t,h in zip(pi,s,alphas)]))
        if len(options)>=n*7:break
    options.sort(key=lambda t:t[0])
    return [row for score,row in options[:n]]
if __name__=='__main__':
    v=F(sys.argv[1]);rows=law_candidates(v,int(sys.argv[2]))
    print('candidates',len(rows),flush=True)
    for i,row in enumerate(rows):
        if solve(v,'full',i,row):break
