"""Standard-library proof replay for five nearly equal trace weights."""
import gzip
import json
import sys
import zipfile
from fractions import Fraction as Q
from math import isqrt
from cover import partition, B, C_MIN
from verify import certify

def white_budget(epsilon, mutation, b):
    center = Q(3, 5)
    low, high = center-epsilon, center+epsilon
    scale = 10**12
    def floor_root(t):
        return isqrt(t.numerator*scale**2//t.denominator)
    rlo = Q(floor_root(1-high), scale)
    rhi = Q(1+floor_root(1-low), scale)
    if mutation == 'root':
        rlo += Q(1,100)
    assert 0 < rlo and rlo**2 <= 1-high <= 1-low <= rhi**2 < 1
    glow, ghigh = 1/rhi-1, 1/rlo-1
    # Sum r_i^2=2. The concave sum of the five r_i has a minimizing box
    # vertex under sum c_i=3. Such vertices have traces low,low,.6,high,high.
    low_trace_root = Q(floor_root(1-low), scale)
    mid_trace_root = Q(floor_root(1-center), scale)
    assert 0 < low_trace_root and low_trace_root**2 <= 1-low
    assert 0 < mid_trace_root and mid_trace_root**2 <= 1-center
    denom_lo = 2+2*rlo+2*low_trace_root+mid_trace_root
    lam_hi = 1/denom_lo
    # p_i=lambda*c_i/g_i; h_i=b*p_i*g_i^2*(1-c_i).
    # Common signal follows from the degree-two identity
    # r(1+r)+2(1-r^2)-r(1-r)=2, where r=sqrt(1-c).
    def signal_factor(r):
        binary_factor = 2 if mutation == 'binary' else 1
        return r*(1+r)+2*(1-r*r)-binary_factor*r*(1-r)
    assert all(signal_factor(r)==2 for r in map(Q,(0,1,2)))
    excess = (1+2*b)*ghigh-(1-b)*glow
    assert excess>0
    white_hi = 1-b+lam_hi*(1-low)*excess
    return b/(b+white_hi)

def main():
    if not __debug__:raise RuntimeError('Assertions required')
    mode=sys.argv[1] if len(sys.argv)>1 else ''
    assert mode in ('','omit','slot','binary','root','overclaim')
    epsilon=Q(1,100)
    assert B == Q(843,1000) and C_MIN == Q(3,5)-epsilon
    leaves, keys, _=partition()
    with zipfile.ZipFile(sys.argv[0]) as z:
        records=json.loads(gzip.decompress(z.read('corners.json.gz')))
    if mode=='omit':records.pop(next(iter(records)))
    if mode=='slot':next(iter(records.values()))[0][2][0]=-1
    assert set(records)=={','.join(map(str,k)) for k in keys}
    for k in keys:certify(k, records[','.join(map(str,k))])
    bound=white_budget(epsilon,mode,B)
    threshold=Q(75183,100000) if mode=='overclaim' else Q(37591,50000)
    assert bound>threshold>Q(3,4)
    from collections import Counter
    print('EXACT four-ray visibility', B, 'leaf side counts (units 1/512)', sorted(Counter(h for _,h in leaves).items()))
    print('EXACT trace band', C_MIN, Q(3,5)+epsilon, 'four-ray leaves',len(leaves),'vertices',len(keys))
    print('EXACT five-ray visibility >',threshold,'; rational lower bound',bound)
    wider = white_budget(Q(3,200), '', Q(211,250))
    assert wider > Q(15001,20000)
    print('CONDITIONAL 0.585 to 0.615: a four-ray cover at 211/250 suffices for visibility > 15001/20000')
if __name__=='__main__':main()
