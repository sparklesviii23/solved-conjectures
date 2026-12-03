"""Exact Hesse polar neighborhoods and anchor-only obstruction."""
import json
import sys
import zipfile
from fractions import Fraction as F
from pathlib import Path
if not __debug__:raise RuntimeError('Assertions required')
here=Path(sys.argv[0]).resolve()
if here.suffix!='.pyz':sys.path.insert(0,str(here.parent.parent/'qutrit-seven-ray-universal-075'))
from algebra import roots
import sharp
def replay(mode=None):
    if here.suffix!='.pyz':data=(here.parent.parent/'qutrit-seven-ray-universal-075/hesse-sharp.json').read_bytes()
    else:
        with zipfile.ZipFile(here) as z:data=z.read('hesse-sharp.json')
    sharp.check(json.loads(data),'balance' if mode=='mass' else None)
    r=F(1,180) if mode!='radius' else F(1,160)
    # The reference matrices for each used triple have G=Z*Z,
    # diagonal 2, squared off-diagonals 1, characteristic x^3-6x^2+9x-3.
    a=F(23,50);assert 2-a>0 and (2-a)**2-1>0 and 3-9*a+6*a*a-a**3>0
    sigma=F(479,1000);assert 2*sigma**2<a
    # Chord distance in the favorable phase, including the direct unitary on any vector.
    chord=F(1001,1000)*r
    assert 2*r*r<(1+roots(1-r*r)[0])*chord*chord
    error=roots(3)[1]*chord
    assert error<sigma
    polar_change=2*error/(2*sigma-error)
    tau=(1-F(7931284,10**7))/3
    assert roots(tau)[1]+polar_change+chord<roots(F(1,12))[0]
    # All choices of labels on a Hesse-ray-anchored basis.
    overlap=F(1,2)
    if mode=='overlap':overlap=F(1,4)
    projected=(overlap-overlap**2)/(1-overlap**2)
    upper=max(F(2),overlap**2+2,1+(1-overlap**2)*(1+roots(1-projected**2)[1]))
    assert upper+6*r<F(5,2)
    print('EXACT all 36 Hesse seven-subsets, every independent projector perturbation <=',r,
          ': full G1+ wins for every cost; fixing any input ray as an axis fails for equal isotropic costs')
def main():
    if sys.argv[1:]==['--mutations']:
        import subprocess
        for mode in ('radius','overlap','mass'):
            t=subprocess.run([sys.executable,'-IS',str(here),mode],capture_output=True,text=True,cwd='/tmp')
            assert t.returncode and 'AssertionError' in t.stderr,mode
            print('REJECTED',mode)
        return
    assert len(sys.argv)<=2
    replay(sys.argv[1] if len(sys.argv)>1 else None)
if __name__=='__main__':main()
