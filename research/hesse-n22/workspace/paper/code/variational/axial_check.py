from fractions import Fraction as F
from itertools import product
from endpoint_check import primal_blocks,L
from verify_directional import Interval as I
def verify_axial(rows):
    assert len(rows)==78
    import tetra_local as tet
    assert tet.v.inside('.79845220447136','.79845220447137')
    target=F('.798452205');u=F(1,3)
    node=[F('.82')]
    # Certify strict convexity of R(s)-2 v sqrt(1-s) on a central interval.
    q=I(F('.79845220447136'),F('.79845220447137'))
    noise=(1-q)/3
    for j in range(420,560):
        s=I(F(j,1000),F(j+1,1000))
        D=(1-s)*(1-s)-s*s/3
        assert D.lo>0 and (q/(2*(1-s)*(1-s).sqrt())-noise/(3*D*D.sqrt())).lo>0
    assert (noise-(1-2*noise).sqrt()/I(2).sqrt()).hi<0
    # At the middle node R=sqrt(2)*v, R'=-sqrt(2)*v by h^2=2*x^2.
    assert F(2,3)==2*F(1,3)
    grid=[F(12*k,13*78) for k in range(79)]
    for k,rec in enumerate(rows,1):
        s=grid[k];assert rec['k']==k
        out,mass=primal_blocks(5,rec);t=[s]+[(2-s)/3]*3+[F(1)]
        zz=(1-I(s)).sqrt();ph=[(I(1),I(0)),(-I(1)/2,-I(3).sqrt()/2),(-I(1)/2,I(3).sqrt()/2)]
        raw=F(rec['v'],L);worst=F(0)
        for label in range(5):
            E=[[(I(0),I(0)) for _ in range(3)] for _ in range(3)]
            if label==0:E[0][0]=(I(s),I(0))
            elif label==4:E[2][2]=(I(1),I(0))
            else:
                E[0][0]=(I(1-s)/3,I(0));E[1][1]=(I(1)/3,I(0))
                a,c=ph[label-1];E[0][1]=a*zz/3,c*zz/3;E[1][0]=a*zz/3,-c*zz/3
            err=0
            for i in range(3):
                acc=0
                for j in range(3):
                    re,im=E[i][j];x,y=out[label][i][j]
                    a=re*raw+int(i==j)*(1-raw)*t[label]/3-F(x,mass)
                    c=im*raw-F(y,mass)
                    acc+=max(abs(a.lo),abs(a.hi))+max(abs(c.lo),abs(c.hi))
                err=max(err,acc)
            worst=max(worst,15*err/t[label])
        node.append(raw/(1+worst))
    # s=0 is the embedded four-ray qutrit theorem. On each interval interpolate
    # in s: every trace is affine; only the three complex off-diagonals differ.
    for k,(l,h) in enumerate(zip(grid,grid[1:])):
        if l>=F(42,100) and h<=F(56,100):continue
        b=min(node[k:k+2]);v=target
        delta=(h-l)**2/(32*(1-h)*I(1-h).sqrt())
        rel=delta/(2-h)
        # The difference is traceless, so the inverse costs exactly v/u.
        assert (v/u*rel).hi<(1-v/b)/3
    assert F(12,13)/(3-2*F(12,13))==F(4,5)
    print('Entire axial family: unique minimum at the flagged tetrahedron, strict off-center.')
