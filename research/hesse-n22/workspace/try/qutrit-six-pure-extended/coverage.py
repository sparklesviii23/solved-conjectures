"""Verify the three adjacent bands and the independent final-band calculation."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
from fractions import Fraction as Q
assert __debug__
total=0
last=Q('2.30')
for key,harm in [('cc233',8),('d1238',6),('d1224',6)]:
    lo,hi,n=replay.check(key+'.json.gz')
    assert lo==last
    last=hi
    total+=n+harm
assert last==Q('2.4')
print(total,'positive blocks. New coverage s in [2.30,2.40].')
a,b,m=replay.check('hk24.json.gz')
assert a==Q('2.38') and b==last
print(m+8,'additional positive blocks on the last band.')
print('PASS at 0.79313 with rank-two effect of trace at least 0.60, using prior coverage through s=2.30.')
