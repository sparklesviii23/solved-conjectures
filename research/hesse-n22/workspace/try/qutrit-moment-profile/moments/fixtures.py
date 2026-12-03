"""Replay exact projectors, costs and joint branch scores on archived physical tuples."""
from fractions import Fraction as F
from bounded import row_bound
from rows import root_upper


def replay_fixtures(files):
    from tomography import binary
    import replay
    from deleted import m, multiply
    for name,data in files:
        _,P,c,A,s=replay.load(data)
        I=range(len(c))
        x=[[m.tr(multiply(P[i],P[j])) for j in I] for i in I]
        p=[[m.tr(multiply(A[i],P[j]))/s[i] for j in I] for i in I]
        E=sum(c[i]*c[j]*x[i][j]**2 for i in I for j in I)-F(3,2)
        assert all(sum(c[j]*p[i][j] for j in I)==1 for i in I)
        polar=sum(c[i]*s[i]*row_bound(c,x,p,i,E) for i in I)/3
        v=F(143,200)
        z,d,passes=binary(v,x,p,s)
        for i in I:
            for j in range(i+1):
                assert z[i][j]*s[i]*s[j]==m.tr(multiply(A[i],A[j]))
        print(name,'exact binary assignments passing',len(passes),'of 72',flush=True)
        alpha=(1-v)/3
        # Fixed default r maximizing the conditional pair surplus at each pivot.
        best=None
        for i in I:
            value=alpha*s[i]
            for j in I:
                z=x[i][j]
                a,b=s[i]*p[i][j],s[j]*p[j][i]
                rad=(1-z)*(a+b)**2+z*(a-b)**2
                lower=max(0,root_upper(rad)-F(1,10**16))
                value+=c[j]*(alpha*(1-z)*s[j]-(a+b-lower)/2)/2
            value+=max(s[r]*(alpha-F(1,2)+p[r][i]/2) for r in I)
            best=value if best is None else max(value,best)
        assert best>0 or polar<=alpha
        # Bounds are rounded conservatively before printing.
        scaled=lambda z: z.numerator*100000//z.denominator
        print(name,'m in grid cell',scaled(min(s)),'E in grid cell',scaled(E),
              'polar upper <=',F(scaled(polar)+1,100000),'pair surplus >=',F(scaled(best),100000), flush=True)
