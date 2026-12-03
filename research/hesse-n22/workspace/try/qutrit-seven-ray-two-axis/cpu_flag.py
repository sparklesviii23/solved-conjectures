"""Standard-library exact replay of the polar pair on an exact or approximate qubit plane."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from itertools import combinations
import json
import subprocess
import sys
import zipfile

HERE=Path(__file__).resolve().parent
SCALE=10**14
def rootlo(x):
    assert x>=0
    return F(isqrt(x.numerator*SCALE*SCALE//x.denominator),SCALE)
def rootup(x):
    q=rootlo(x)
    return q if q*q==x else q+F(1,SCALE)

def lower(x,b2):
    """Lower bound on the best score divided by s_i+s_j."""
    assert 0<=x<=1 and b2>=0
    L=(1-rootlo(1-x))/2
    return (F(21,20)-F(111,10)*L)/12 -rootup(x*b2)/2-b2

def conj(a):return a[0],-a[1]
def prod(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def norm(a):return a[0]**2+a[1]**2
def gram(r):
    def inner(x,y):
        p=[prod(conj(a),b) for a,b in zip(x,y)]
        return sum(v[0] for v in p),sum(v[1] for v in p)
    return [[inner(x,y) for y in r] for x in r]
def values(G,f,i,j):
    nf=G[f][f][0]
    b=prod(G[i][f],G[f][j])
    gij=(G[i][j][0]-b[0]/nf,G[i][j][1]-b[1]/nf)
    pi=G[i][i][0]-norm(G[f][i])/nf;pj=G[j][j][0]-norm(G[f][j])/nf
    if pi==0 or pj==0:return None
    x=norm(gij)/(pi*pj)
    b2=max(norm(G[f][i])/(nf*pi),norm(G[f][j])/(nf*pj))
    return x,b2

def fractions(case):
    a,b=case['r']
    return [[(F(str(x)),F(str(y))) for x,y in zip(q,t)] for q,t in zip(a,b)]
def find_record(c):
    r=fractions(c);G=gram(r);best=None
    for f in range(7):
        for i,j in combinations([k for k in range(7) if k!=f],2):
            v=values(G,f,i,j)
            if v is None:continue
            val=lower(*v)
            if val>0 and (best is None or val>best[0]):best=val,(f,i,j)
    if best is None:return
    q=best[0]
    return dict(name=c['name'],r=c['r'],triple=best[1],per_pair_trace_lower=int(q*10**10))

def read_records():
    script=Path(sys.argv[0])
    if script.suffix=='.pyz':
        with zipfile.ZipFile(script) as z:return json.loads(z.read('cpu_flag_records.json'))
    return json.loads((HERE/'cpu_flag_records.json').read_text())
def verify(mutation=None):
    assert __debug__
    denom=3 if mutation!='bloch' else 4
    # In a supporting face not containing the origin the closest point uses <=3
    # vertices. If the origin is in the convex hull it uses <=4 vertices.
    assert (1+F(1,3))/denom-F(1,3)>=F(1,9)
    assert (1+F(1,3))/4-F(1,3)==0
    leakage=F(7,74);sq=4*leakage*(1-leakage)
    assert sq==F(469,1369) and F(21,20)-F(111,10)*leakage==0
    assert sq>F(1,3)
    ratio=F(1,125) if mutation!='tilt' else F(1,100)
    assert lower(F(1,3),ratio**2)>F(1,6000)
    assert lower(F(1,3),0)>F(1,400)
    records=read_records()
    for c in records:
        ops=values(gram(fractions(c)),*c['triple'])
        bound=lower(*ops)
        claimed=F(c['per_pair_trace_lower'],10**10)
        if mutation=='record':claimed+=1
        assert bound>=claimed>0
    print('EXACT any conditioned flag plus qubit rays: repeated label or two-axis rule at 3/4; residual rotation margin > (s_i+s_j)/400')
    print('EXACT robust anchored branch: tan tilt <= 1/125 and projected squared overlap <= 1/3 give margin > (s_i+s_j)/6000')
    print('EXACT decimal-projector cases replayed:',len(records))

if __name__=='__main__':
    if sys.argv[1:]==['--mutations']:
        for m in ['bloch','tilt','record']:
            proc=subprocess.run([sys.executable,'-IS',str(Path(sys.argv[0]).resolve()),m],capture_output=True, text=True,cwd='/tmp')
            assert proc.returncode!=0 and 'AssertionError' in proc.stderr,(m,proc.stdout)
            print('REJECTED',m)
    else:verify(sys.argv[1] if len(sys.argv)>1 else None)
