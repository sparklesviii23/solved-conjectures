"""Specialization to three pairs of antipodal phases."""
from pathlib import Path
import sys,gzip,json
from fractions import Fraction as Q
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
def binary(g,p):
    assert g==2
    return replay.sqrt_down(p[0]*p[1])
if __name__=="__main__":
    replay.W=Q(8187,10000)
    replay.COS=replay.sqrt_down(Q(3,4))
    replay.amplitude=binary
    with gzip.open('binary.gz','rt') as f:d=json.load(f)
    assert all(d['cases'])
    replay.check(d)
