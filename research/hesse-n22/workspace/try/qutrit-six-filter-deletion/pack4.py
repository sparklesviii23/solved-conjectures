"""Translate a degree-(8,6,4) numerical iterate to ordinary explicit rows."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'qutrit-support-descent'))
import pack, export
import verify3,verify4,verifyq,verify_extra,verifyk
from fractions import Fraction as Q
def parameters(data):
    v=Q(data['v']);alpha=(1-v)/3
    D,inc,a,b,c,k=data['dims']
    assert [D,inc,a,b,c,k]==[2,0,8,6,4,2]
    m=Q(data['lo'])
    assert 0<v<1 and 1/(1/alpha-2)<=m<=1
    return v,alpha,D,inc,a,b,c,k,m
def small(data):
    v,alpha,D,inc,a,b,c,k,m=parameters(data)
    assert data["side"]==4
    yield from verify4.specs(data)
    for colors,co,poly,d in verify4.more_specs(a,b,c,4):
        for mode,i,j in verify4.orbits(colors):
            yield mode,i,j,co,poly,d
    for e,inds in [(verify4.UU,[0,1]),(verify4.UUV,[0,1,2]),(verify4.UVW,[0])]:
        for i in inds:yield 'P',i,0,[(1,e)],[verify4.ZERO],c
for module in (verify3,verify4,verifyq,verify_extra,verifyk,pack,export):
    module.params=parameters
verify3.specs=small
pack.pack(sys.argv[1],sys.argv[2],4,0,float(sys.argv[4]),.4,8,6,4)
export.export(sys.argv[2],sys.argv[3])
