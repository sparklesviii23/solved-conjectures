"""Attempt a visibility substitution with the exact same Gram matrices and tables."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import cert,tables
from cert import F,ROOT,json,gzip
assert __debug__
with gzip.open(ROOT/'p725.gz') as f:d=json.load(f)
v=F(3,4)
T=[a/d['scale'] for a in cert.check(d['x'],d['D'],v)]
# A higher v increases R=1/alpha-2, so the trace endpoints alone would
# reject a naive substitution. Test the Hesse pair directly as well.
f=tables.profiles(T)
value=sum((a+F(3,8)*b)*F(1,4)**i for i,(a,b) in enumerate(zip(f[2],f[5])))
score=F(56,27)*value
print('projected certificate lower estimate at v=3/4 on Hesse',score)
assert score<0
print('substitution fails on the Hesse pair expression')
