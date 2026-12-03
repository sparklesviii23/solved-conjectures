from fractions import Fraction as F
from itertools import product
from chart import rows,CENTER
from enclose import Jet,I,jet,upper_root
def curvature(box):
    c=[1-a[1] for a in box[:4]]+[sum(a[0] for a in box[:4])-1]
    sup=[1-a[0] for a in box[:4]]+[sum(a[1] for a in box[:4])-1]
    bounds=[[F(0)]*6 for i in c]
    for k in range(6):
        geom=rows([Jet(I.box(*ab),j==k) for j,ab in enumerate(box)],lambda x:x.sqrt())
        for i,(a,b) in enumerate(geom):
            pairs=[(jet(t),jet(u)) for t,u in zip(a,b)]
            d2=sum((t.d.mag()+u.d.mag())**2 for t,u in pairs)
            h2=sum((t.h.mag()+u.h.mag())**2 for t,u in pairs)
            bounds[i][k]=2*(upper_root(sup[i]*h2)+d2)
    return bounds
def budget(width,parts=1):
    """Subdivision bounds derivatives only; interpolation always uses the 64 outer vertices."""
    low=[c-width for c in CENTER]; high=[c+width for c in CENTER]
    cs=[1-c for c in high[:4]]+[sum(low[:4])-1]
    B=[[F(0)]*6 for i in cs]
    for idx in product(range(parts),repeat=6):
        cur=curvature([(l+i*2*width/parts,l+(i+1)*2*width/parts) for l,i in zip(low,idx)])
        B=[[max(a,b) for a,b in zip(row,other)] for row,other in zip(B,cur)]
    return [sum(row)*width**2/(2*c) for c,row in zip(cs,B)]
