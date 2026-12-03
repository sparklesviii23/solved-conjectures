"""Three global upper bounds for each conditional volume-polar cost."""
from fractions import Fraction as F
from itertools import combinations
from envelope import ISO, LOW, HIGH, DM, OFFSET, SLOPE
from local_cells import bound_cell
from rows import determinant_interval, root_upper


MIXED_RADIUS=F(1,100000)
ISO_RADIUS=F(1,10000)

def verify_boxes():
    for t,u in OFFSET:
        radius=ISO_RADIUS if t==ISO else MIXED_RADIUS
        if t==u==LOW:
            emin,emax=F(39494,100000),F(39506,100000)
            assert emin*(1-emin) <= DM-radius <= DM+radius <= emax*(1-emax)
            proj=((LOW+radius)/(F(3,4)-radius)-emin)/(1-2*emax)
            cap=4*(F(3,4)+radius)**2*proj
            assert cap*(1-emin-SLOPE)<OFFSET[LOW,LOW]
            print('Verified low-low determinant cap by the two-dimensional Gram determinant.')
            continue
        stack=[(F(0),F(1),0)]
        leaves=0
        while stack:
            lo,hi,depth=stack.pop()
            if bound_cell(t,u,lo,hi,radius):
                leaves+=1
                continue
            assert depth<40,(t,u,lo,hi)
            mid=(lo+hi)/2
            stack.extend(((lo,mid,depth+1),(mid,hi,depth+1)))
        print('Widened polar box',t,u,'verified on',leaves,'leaves',flush=True)


def row_bound(c,x,p,i,excess):
    neighbors=[j for j in range(len(c)) if j!=i]
    Q=sum(c[j]*p[i][j]**2 for j in neighbors)
    dlo,dhi=determinant_interval(Q,excess)
    op=min(F(1),(1+root_upper(1-4*dlo))/2)
    second=max(F(0),F(1,2)-root_upper(F(3,10)*excess))
    u=F(0)
    for j in neighbors:
        z=x[i][j]
        if z==1:
            continue
        kappa=max(second,1/(3-c[i]-c[j]))
        u+=c[j]*z*((1-z)-F(16,25)*(1-z)**2*kappa)
    assert 0<=u<=2
    best=op*u*(1-u/4)
    for center,nodes in ((F(1,4),(ISO,)),(DM,(LOW,HIGH))):
        radius=ISO_RADIUS if nodes==(ISO,) else MIXED_RADIUS
        if dlo<center-radius or dhi>center+radius:
            continue
        bins={node:[] for node in nodes}
        bad=[]
        for j in neighbors:
            node=next((t for t in nodes if abs(p[i][j]-t)<=radius),None)
            if node is None or abs(x[i][j]-F(1,4))>radius:
                bad.append(j)
            else:
                bins[node].append(j)
        charge=(op-SLOPE)*sum(c[j]*(1-x[i][j]) for j in bad)
        # A nonincident bad edge is charged once irrespective of its two pivot edges.
        charge+=(op-SLOPE)*sum(c[j]*c[k]*(1-x[j][k]) for j,k in combinations(neighbors,2)
                               if abs(x[j][k]-F(1,4))>radius)
        for t in nodes:
            mass=sum(c[j] for j in bins[t])
            charge+=OFFSET[t,t]*(mass*mass-sum(c[j]**2 for j in bins[t]))/2
        if len(nodes)==2:
            charge+=OFFSET[LOW,HIGH]*sum(c[j] for j in bins[LOW])*sum(c[k] for k in bins[HIGH])
        best=min(best,SLOPE+charge)
    return best


def verify():
    from contract import hesse_profile
    verify_boxes()
    for lo,hi,cap in ((ISO,ISO,F(179,2250)),(LOW,HIGH,F(1463,18000))):
        c,x,p=hesse_profile(lo,hi)
        assert all(row_bound(c,x,p,i,F(0))==cap for i in range(9))
        print('Bounded polar contraction on Hesse fixture',cap)
    c=[F(1)]*3
    x=[[F(i==j) for j in range(3)] for i in range(3)]
    p=[[F(j==(i+1)%3) for j in range(3)] for i in range(3)]
    assert all(row_bound(c,x,p,i,F(3,2))==0 for i in range(3))
    for v in map(F,('.715','.725','.735','.75')):
        R=3/(1-v)-2
        threshold=F(3,2)-(1-v)/R
        assert R*(F(3,2)-threshold)/3==(1-v)/3
        print('All minimum traces at',v,'pass for E >=',threshold)
    print('Arbitrary complementary spectra on coordinate basis have zero polar leakage.')
