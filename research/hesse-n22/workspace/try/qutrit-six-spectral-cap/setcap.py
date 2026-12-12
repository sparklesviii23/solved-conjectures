"""Add the cap metadata to the expanded numerical candidate, for the exact checker."""
import sys,gzip,json
from fractions import Fraction
src,out,cap=sys.argv[1:]
with gzip.open(src,'rt') as f:obj=json.load(f)
u=Fraction(cap)
obj['cap']=[u.numerator,u.denominator]
with open(out,'wb') as f:f.write(gzip.compress(json.dumps(obj,separators=(',',':')).encode(),mtime=0))
