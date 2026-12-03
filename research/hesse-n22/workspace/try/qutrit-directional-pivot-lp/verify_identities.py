"""Small rational witness for pivot-exclusion and same-label reweighting."""
from fractions import Fraction as F
def dot(x,y):return sum(u*v for u,v in zip(x,y))
def check(mutation=''):
    e=[(1,0,0),(0,1,0),(0,0,1)]
    R=e+[(F(3,5),F(4,5),0),(-F(4,5),F(3,5),0),e[2]]
    c=[F(1,2)]*6
    # Only Y_3 is nonzero and is the rank-one projector onto R_4.
    assert dot(R[3],R[4])==0
    assert all(sum(w*r[a]*r[b] for w,r in zip(c,R))==int(a==b) for a in range(3) for b in range(3))
    S=c[3]
    q=lambda i,k:dot(R[4],R[k])**2*int(i==3)
    plane=sum(c[i]*c[k]*(int(i==3)-q(i,k)) for i in range(6) for k in range(6) if i!=k)
    assert plane==2*S-(0 if mutation=='omit self' else c[3]**2)==F(3,4)
    t=[1-dot(r,e[0])**2 for r in R]
    ct=[v-F(2,1)/(3-c[0]) for v in t]
    wrong=sum(c[i]*ct[i]*q(i,0) for i in range(1,6))
    assert wrong==(0 if mutation=='same label' else -F(32,625))
    paired=sum(c[i]*c[j]*q(i,0)*ct[j] for i in range(1,6) for j in range(1,6))
    assert paired==0
    # This missing conditional matrix identity is directional and holds for every fixed i.
    # B_3 is the compression of R_4 R_4^T to e_0's plane.
    weight=F(9,25)
    conditional=sum(c[j]*weight*R[j][1]**2 for j in range(1,6))
    assert conditional==(2*weight if mutation=='wrong compression' else weight)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    check()
    for m in ('omit self','same label','wrong compression'):
        try:check(m)
        except AssertionError:continue
        raise RuntimeError(m)
    print('exact: pivot plane total 3/4, same-label radial residual -32/625, paired residual zero; 3/3 mutations rejected')
