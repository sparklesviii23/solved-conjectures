"""Exact necessary signs applied to the rounded moment coordinates only."""
import gzip,json
from fractions import Fraction as Q
a=Q('.1295')
c=Q(7,16)
assert __debug__
def curve(i):return (Q(1),(i+(2-i)*a)/2,a**(2-i))
for name in ['obs24','obs27']:
    with gzip.open(name+'.json.gz','rt') as f:
        rows=json.load(f,parse_float=Q)['layers'][0]['moments']
    # Coordinates of s_i, u_i s_i, u_i^2 s_i, restoring the exchanged term.
    moments=[Q(0)]*3
    for (i,j,k,b,m),v in rows:
        if k not in (2,3) or b or m:continue
        for l,y in enumerate(curve(i if k==2 else j)):moments[l]+=v*y
    val=moments[2]-2*c*moments[1]+c*c*moments[0]
    print(name,'floor at 1e-10',*[int(w*10**10//1) for w in moments])
    print("square about 7/16",val)
    print("minimum square",moments[2]-moments[1]**2/moments[0])
    if name=='obs24':assert val<Q(-7,1000)
