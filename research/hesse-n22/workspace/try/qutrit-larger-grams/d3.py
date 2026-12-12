"""Third conditional overlap power in addition to the four-label test."""
from fit import *
import fit as engine,split
def extended(D,inc,alpha,m,a,b,c,k=2):
    if inc:yield from extra.search(3,inc,alpha,m,a,b,c,k)
    else:yield from quartic.gram(3,inc,alpha,m,a,b,c,k)
engine.quartic.gram0=engine.quartic.gram
import types
proxy=types.SimpleNamespace(gram=extended)
# fit imports quartic as global. Keep the current module reference unmodified.
engine.quartic=proxy
if __name__=='__main__':engine.fit(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
