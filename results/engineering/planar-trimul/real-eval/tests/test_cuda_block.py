"""© 2026 Vlad-Andrei Pomirleanu."""
from src.cuda_block import *


def test_contraction():
    torch.manual_seed(101)
    for r in (4,8):
        p=Packed(64,r,'cpu',torch.float64,b=8,chunk=3)
        w=weights(8,'cpu',torch.float64)
        z=torch.randn(64,64,8,dtype=torch.float64)
        state=p.compress(z)
        for incoming in (True,False):
            got=p.block(state,w,incoming)
            x=p.decode(state)
            a,b=operands(x,w)
            a,b=[p.decode(p.compress(h)).movedim(-1,0) for h in (a,b)]
            y=a.mT@b if incoming else a@b.mT
            # Near tiles use the exact product. Far samples use orthogonal projection.
            m=p.m
            t=y.view(8,m,8,m,8).permute(1,3,0,2,4).flatten(0,1)
            h=p.q@p.q.T
            yp=h@t@h
            yp[p.uv]=t[p.uv]
            yp=yp.view(m,m,8,8,8).permute(0,3,1,4,2).reshape(64,64,8)
            ref=p.decode(p.compress(update(x,yp,w)))
            assert (p.decode(got)-ref).abs().max()<1e-10
            if r==8:
                assert (p.decode(got)-dense(z,w,incoming)).abs().max()<1e-10


if __name__=='__main__':
    test_contraction()
