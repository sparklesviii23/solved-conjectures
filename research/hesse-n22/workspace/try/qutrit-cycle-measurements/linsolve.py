import math
from fractions import Fraction as Q
def solve(cols,base):
    n=len(cols)
    rows=[]
    for r in zip(*cols,base):
        m=math.lcm(*(x.denominator for x in r))
        rows.append([x.numerator*(m//x.denominator) for x in r])
    den=1
    for j in range(n):
        k=next(i for i in range(j,10) if rows[i][j])
        rows[k],rows[j]=rows[j],rows[k]
        head=rows[j];pivot=head[j]
        for i in range(j+1,10):
            c=rows[i]
            for k in range(j+1,n+1):
                c[k],rem=divmod(c[k]*pivot-c[j]*head[k],den)
                assert rem==0
            c[j]=0
        den=pivot
    assert all(r[-1]==0 for r in rows[n:])
    z=[Q(0)]*n
    for j in reversed(range(n)):
        z[j]=(Q(rows[j][-1])-sum(rows[j][k]*z[k] for k in range(j+1,n)))/rows[j][j]
    assert all(sum(x*w for x,w in zip(r,z))==b for r,b in zip(zip(*cols),base))
    return z
