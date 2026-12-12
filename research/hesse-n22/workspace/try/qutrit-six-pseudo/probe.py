"""Diagnostic moments. Missing directions and the row extension do not certify infeasibility."""
import moments
from moments import m
import sys,numpy as np
from itertools import product,combinations
def inspect(tag):
    d=moments.dual(tag)
    def val(e=m.ZERO,H=m.I):
        return moments.triple(d,e,H)
    def mass(e):
        a=val(e)
        return tuple(v/a for v in (val(e,m.I*m.det),val(e,m.I*m.xx),val(e,m.Y)))
    u=val(m.U)
    print(tag,'mass, J, D0',*(round(x,8) for x in (u,val(m.UU)/u,val()/u)))
    for e in (m.ZERO,m.U,m.UV,m.UVW,(2,1,1)):
        try:print(e,'D, x, Y',*(round(x,6) for x in mass(e)))
        except KeyError:pass
    for b in (m.ZERO,m.U,m.V,m.UV):
        def fn(e,H):
            return val(m.add(e,b),H)/val(b)
        for A,rows in [
            ('1,u,v,w,uv,uw,vw',[(e,m.one) for e in product(range(2),repeat=3) if sum(e)<=2]),
            ('1,u,v,w',[(e,m.one) for e in (m.ZERO,m.U,m.V,m.W)]),
            ('1,u,v,w,x',[(e,m.one) for e in (m.ZERO,m.U,m.V,m.W)]+[(m.ZERO,m.xx)]),
            ('x^0..2',[(m.ZERO,g) for g in (m.one,m.xx,m.xx*m.xx)])]:
            try:
                M=np.array([[fn(m.add(e,h),m.I*(g*j)) for e,g in rows] for h,j in rows])
            except KeyError:continue
            w=np.linalg.eigvalsh(M)
            print('square',b,A,round(w[0],8),round(w[-1],8))
if __name__=='__main__':
    for t in sys.argv[1:]:inspect(t)
