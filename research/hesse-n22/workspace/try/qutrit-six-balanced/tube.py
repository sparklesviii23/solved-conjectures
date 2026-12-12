"""Remove capacity, pair and harmonic blocks. Check two non-tight extensions."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay as r
from fractions import Fraction as Q
import gzip,json
if not __debug__:raise ValueError('Run without -O')
src=Path(__file__).resolve().parent
def slim():
    c=r.read(src/'low.gz')
    c['kernels']=[];c['harmonic']=[]
    c['triples']=[a for a in c['triples'] if a[0]!='P']
    assert all(t[3]==0 for t in c['triples'])
    dat=gzip.compress(json.dumps(c,separators=(',',':')).encode(),mtime=0)
    if '--create' in sys.argv:(src/'slim.gz').write_bytes(dat)
    assert c==r.read(src/'slim.gz')
    return c
def check(c):
    assert Q(c['v'])==Q(397,500) and not c['kernels'] and not c['harmonic']
    assert all(t[0]!='P' and not t[3] for t in c['triples'])
    print('retained positive blocks',len(c['triples'])+len(c['quartets']))
    p=r.Proof(c)
    net=p.run()
    L=c['scale'];z=c['z']
    beta=Q(sum(abs(j) for j in z[:-3]),4*L)+Q(abs(z[-2])+abs(z[-3]),5*L)
    raw=[0]*3
    for k,i,j,x,t,b in c['transfer']:
        if (i==t)+sum(l%4==t for l in x):raw[k]+=abs(b)
    print("centering",beta,"used transfer sums",raw,"scale",L)
    error=120*(beta+Q(3,2)**4*Q(9*raw[0]+36*raw[1]+4*raw[2],9*L))
    radius=Q(3,200000)
    assert net>radius*error
    print('residual frame radius',radius,'net',net-error*radius)
    # Strictly above t_H. The square-root comparison avoids transcendental input.
    v=Q(79313,100000);t=3+6*v
    assert t>6 and t*(t-6)**2>24
    a=(1-v)/3
    d=Q(11,20000)
    assert a>p.alpha+d*d and (a-p.alpha-d*d)**2>4*d*d*p.alpha
    print('individual perturbation radius',d,'at',v)
    print('PASS')
if __name__=='__main__':check(slim())
