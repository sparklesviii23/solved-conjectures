"""Check adjacent closed bands for one rank-two outcome and five ordinary slots."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
assert __debug__
lo=replay.Q('1.56')
blocks=0
for j in range(1,9):
    a,b,n=replay.check('cert%d.json.gz'%j)
    assert a==lo
    lo=b
    blocks+=n+6
assert lo==replay.Q('2.3')
print('PASS. s in [1.56,2.30], B trace >= 0.70, visibility 0.79313.')
print(blocks,'positive matrices including 48 harmonic blocks.')
