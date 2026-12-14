"""Two coefficients for the conditional variance. Python standard library."""
from pathlib import Path
import runpy
from types import FunctionType
if not __debug__: raise RuntimeError("Assertions required")
lib=runpy.run_path(str(Path(__file__).resolve().parents[1]/'qutrit-polar-conditional-variance/verify.py'))
P,F,S=[lib[k] for k in ('P','F','S')]
def verify(Kv=F('.0195'),Ks=F('.027'),L=F('.09')):
    def coeff(K,H):
        tests,guards=lib['coeff'](K,H)
        U=3+6*P({(1,0):(S,S)})
        z=P({(0,1):(S,S)})/9
        g=(U-3)/2
        w=z*g**2
        s=2*U*w-U*(U-6)/4
        r=s/3+F(1,4)
        extra=(Ks-K)*s**2*(1-z*g)**4/3
        assert len(tests)==7
        return [v+extra*((2*r)**2 if k in (1,2) else 1)
                for k,v in enumerate(tests)],guards
    print("dispersion",Kv,"sum",Ks,"remainder",L,flush=True)
    # Use the same guards and Bernstein verifier with the new polynomials.
    f=FunctionType(lib['proof'].__code__,dict(lib,coeff=coeff))
    f(Kv,L)
if __name__=="__main__":
    verify()
