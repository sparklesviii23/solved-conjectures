"""Bernstein products in the six-slot contact frame weights."""
import spherical,fit,pool,sdp,solver,quartic
from moment3 import *
import os,sys
def terms(pattern,l,h):
    t={ZERO:1}
    for i,(a,b) in enumerate(pattern):
        delta=[U,V,W][i]
        for j in range(a+b):
            q={}
            X,Y=(1,-l) if j<a else (-1,h)
            for e,v in t.items():
                for p,f in [(add(e,delta),X),(e,Y)]:q[p]=q.get(p,0)+f*v
            t=q
    return [(v,e) for e,v in t.items() if v]
def spec():
    for a in range(3):
        for b in range(2):
            for c in range(b+1):
                yield ((a,2-a),(b,1-b),(c,1-c)),(0,1,1 if b==c else 2)
def proposal(d,inc,alpha,m,a,b,c,k=0):
    assert not inc
    yield from columns(d,0)
    L=F(os.getenv('LO','.75'));H=F(os.getenv('HI','2.25'))
    for i,(p,c0) in enumerate(spec()):
        yield from sdp.blocks1(('box',i),c0,terms(p,L,H),[ZERO],a,alpha,None,0)
    for e,indices in [(UVW,[0]),(UV,[0,2]),(U,[0,1]),(ZERO,[0])]:
        for i in indices:yield from sdp.capacity(('psd',e,i),e,i,b,0)
    if os.getenv('ANG'):
        for (mode,j,h,i),row in spherical.blocks2():
            if i>=2:continue
            R=[(0,t) for t in range(2)]
            Q=[]
            for l,x in enumerate(R):
                for o,y in enumerate(R[:l+1]):
                    t=list(spherical.terms((mode,j,h,i),x,y))
                    if l!=o:t+=list(spherical.terms((mode,j,h,i),y,x))
                    Q.append(writefields(fields(t)))
            yield ('ang',mode,j,h,i),len(R),Q
def setup():
    os.environ.setdefault('UNIT','2')
    os.environ.setdefault('MINORS','1')
    eng=pool.setup()
    quartic.gram=proposal
    return eng
if __name__=='__main__':
    assert N==6
    v,d,a,b=sys.argv[1:]
    setup().fit(int(d),0,float(v),.4,int(a),int(b),0)
