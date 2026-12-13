"""Chain adjacent bands. Requires the sibling pure-cost replay."""
from fractions import Fraction as Q
import gzip,json,sys
from pathlib import Path
assert __debug__
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'qutrit-six-pure-extended'))
import replay
files=['d1245','d1247','d1249','d12half']
last=Q('2.4')
number=0
for name in files:
    path=name+'.json.gz'
    with gzip.open(path,'rt') as f:raw=json.load(f)
    assert raw[-1]==[2,4] and len(raw[-2])==8
    a,b,n=replay.check(path)
    assert n==8106 and a==last
    last=b
    number+=n+8
assert last==Q('2.5')
print('PASS total positive blocks',number,'endpoint',last,'trace bound',3-last)
