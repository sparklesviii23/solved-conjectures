from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
import nets
from nets import F
sys.path.insert(0,str(nets.base/'qutrit-pure-anchor-rational'))
from plain import inspect,raw
assert __debug__
if __name__=="__main__":
    A=nets.A
    assert 8*A*A*(1-A)*(1-2*A)>(1-A*(3-4*A)-F(637415,10**6))**2
    target,tree=json.loads(Path(sys.argv[1]).read_text())
    assert F(target)==F('.00338972904')
    N=nets.net(F(target))
    print("target",F(target))
    print("nodes, leaves, minimum raw control",raw(inspect(tree),N))
    print("PASS")
