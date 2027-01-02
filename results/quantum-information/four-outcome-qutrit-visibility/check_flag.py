"""Small certificate for three arbitrary planar rays and a separate line."""
from fractions import Fraction as F
import runpy
from pathlib import Path
base=runpy.run_path(str(Path(__file__).with_name('check_family.py')))
I,rt=base['I'],base['rt']
A=F('.0564')


def test(x,y,z):
    def pair(b,c,k):
        u=rt((b*c)/((1-b)*(1-c)))
        v=rt(1-u*u)
        t=(b-c)*F('.19')
        e=((1-v)/2-u*t+(1+v)*t*t/2)/(1+t*t)
        return (k-A)*e
    return pair(x,y,z)+pair(x,z,y)+A*(1+x)*(y-z)*(y-z) < A*(1-x)


def cover(l,h,s,t):
    left=max(F('.26'),1-h-t)
    right=min(F('.37'),1-l-s)
    if left>right or s>right:return 0
    if test(I(l,h),I(s,t),I(left,right)):
        return 1
    assert h-l>F(1,10**6)
    if h-l>=t-s:
        m=(l+h)/2
        return cover(l,m,s,t)+cover(m,h,s,t)
    m=(s+t)/2
    return cover(l,h,s,m)+cover(l,h,m,t)


if __name__=='__main__':
    assert (F('.63')/F('1.37'))**2<4*A*(1-A)
    assert F('.37')<(2*F('.63')*F('.26')*2)**2
    assert (1-3*A)>F('.83079597293')
    print(cover(F('.26'),F('.37'),F('.26'),F('.37')),"three-ray cells")
