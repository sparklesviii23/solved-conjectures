"""Numerical probes only."""
from knots import *
if __import__('sys').argv[1:] == ['dual']:
    from dual import Band
    v='.61';ml='.82';mh='.83';b=Band(v,'.763',ml,mh,pgrid(8),knots(v,ml,mh,1))
    b.solve()
else:
    for v in ['.61','.612']:
        for k in [1,3]:
            for m in ['.82','.8','.83']:
                trygrid(v,m,F(m)+F(1,100),k,8,True)
