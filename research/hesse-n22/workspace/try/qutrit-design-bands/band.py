"""Conditional design-defect tests and second-weight tests."""
import spherical,fit,quartic,solver
from fit import *
from fractions import Fraction as Q
import os,sys
def xx2(i,j):
    x=G[i,j]*G[j,i]
    return x*x-1
def band_terms(k,a,s=1):
    # Ordered triples. Delta is 81 times the design defect less the threshold.
    yield (k,1,1),0,I*xx2(1,2)*s
    yield (k+1,1,0),0,I*xx2(0,1)*Q(2*s,7)
    yield (k,0,0),0,I*((Q(5,6)-a)*Q(81*s,56))
def nu(a,s):
    def col(k,r=1):return writefields(fields(band_terms(k,a,s*r)))
    yield ('nu',s),2,[col(0),col(1,2),col(2)]
    yield ('nux',s),1,[col(1)]
    yield ('nuc',s),1,[writefields(fields(list(band_terms(1,a,3*s))+list(band_terms(2,a,-s))))]
def extra():
    if os.getenv('NU'):yield from nu(Q(os.environ['NU']),int(os.getenv('DIR',1)))
def setup():
    engine=spherical.setup()
    old=quartic.gram
    def new(*args):
        yield from old(*args)
        yield from extra()
    quartic.gram=new
    return engine
if __name__=="__main__":
    engine=setup()
    engine.fit(4,0,float(sys.argv[1]),.4,12,10,6)
