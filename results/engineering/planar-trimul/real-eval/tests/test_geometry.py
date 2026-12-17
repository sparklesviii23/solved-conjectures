"""© 2026 Vlad-Andrei Pomirleanu. Positive and negative controls for geometric screens."""
from types import SimpleNamespace
import numpy as np
from src.health import health


def atom(name,x,y,z):
    return SimpleNamespace(name=name,pos=SimpleNamespace(x=x,y=y,z=z),element=SimpleNamespace(is_hydrogen=False))


def test_ring():
    names=['N1','C2','N3','C4','C5','C6']
    ring=[atom(k,1.4*np.cos(i*np.pi/3),1.4*np.sin(i*np.pi/3),0) for i,k in enumerate(names)]
    ring.append(atom("O3'",1.9,0,-.8))
    def probe(offset):
        return [atom('P',.3+offset,.1,-.8),atom("O5'",.3+offset,.1,.8)]
    crossed=health([ring,probe(0)])
    assert crossed==dict(clashes=0,breaks=0,crossings=1),crossed
    outside=health([ring,probe(4)])
    assert outside==dict(clashes=0,breaks=1,crossings=0),outside


if __name__=='__main__':
    test_ring()
