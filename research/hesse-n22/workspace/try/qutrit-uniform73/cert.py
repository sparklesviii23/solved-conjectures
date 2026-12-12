"""Verify the homogeneous Gram proof and translate it to the joint-envelope pair basis."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'qutrit-constrained-traces'))
from proof import F, json, gzip, gram, I, scalar, ordered, yx, rot, back, blocks, scalar_blocks, directed

def check(data):
    v=F(data['v']);alpha=(1-v)/3
    assert 0<v<1
    R=1/alpha-2
    D=data['D'];t=data['t'];c=data['gram'];scale=data['scale']
    assert D in (8,10,12) and R>=1 and type(scale) is int and scale>0
    assert all(type(a) is int for a in t+c)
    x=iter(c)
    T=gram(x,D).sym();B=gram(x,D);S=gram(x,D).sym();Z0=scalar(x,D)
    assert next(x,None) is None
    U=T+T.perm(rot)+T.perm(back)
    fix=I*(U.tr()*2-T.tr()*3)-U*3
    h9=fix.bound()
    W=B.perm(yx)
    a,d=alpha.as_integer_ratio()
    loss=T*d-I*(T.tr()*a)+((W-B)*d+I*(B.tr()*(d-2*a)-W.tr()*a)).sym()
    r,s=R.as_integer_ratio()
    ratio=(Z0*r-Z0.perm(yx)*s).sym()
    op=(loss+S*d)*r*6+ordered(t).sym()*(r*d)+ratio*(6*d)
    corrected=op*9+(fix*d-I*(fix.tr()*a))*(6*r)
    eta=F(corrected.bound(True),54*d*r)
    e1=F(v*h9,9)+eta
    e2=F(op.bound(True),6*d*r)+F(2*h9,9)
    e=min(e1,e2)
    print('Gram',D,v,'ratio',R,'error',float(e/scale),'h9',h9,'corrected eta',eta,flush=True)
    return v,convert([F(i,scale) for i in t],e/scale)

def convert(t,e=F(0)):
    # 7(Z-I/3)=(7Z-3I+X+Y)-(X+Y-2I/3).
    out=[z/(14 if i%9>=7 else 7) for i,z in enumerate(t[:27])]+list(t[27:])+[-e]
    for j in range(3):
        for k,y in enumerate((0,1)):
            def value(r):
                x=F(r+1,2)
                H=[x+F(1,3),x+F(1,3),4*x/3]
                J=H+[a*y for a in H]+[y-F(2,3),F(y,3),x*y]
                return sum(z*m for z,m in zip(t[9*j:9*j+9],J))/7
            if k==0:a,b=value(0),value(1)
            c,d=value(0),value(1)
            if k:c-=a;d-=b
            out[27+2*j+k]-=c
            out[29+2*j+k]-=d-c
    return out

def load(path):
    with gzip.open(path) as f:return check(json.load(f))
if __name__=='__main__':load(sys.argv[1])
