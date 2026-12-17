"""© 2026 Vlad-Andrei Pomirleanu."""
import json,runpy
from src.audit_math import *
from src.shared import SharedOperator
from planar_trimul import H2Config,h2_trimul


def test_fp16():
    rule=runpy.run_path('tests/test_nucleo_exact_dropin.py')['fp16_pass']
    assert rule(dict(relative_fro=0.00499))
    assert rule(dict(relative_fro=0.01,max_ulp=1))
    assert not rule(dict(relative_fro=0.005,max_ulp=2))
    assert not rule(dict(relative_fro=0.005))


def test_shared():
    rec=json.load(open('results/panel.json'))['10ZT']
    l,p=geometry(rec)
    g=Grid(rec,'dual_tree',32,'cpu')
    torch.manual_seed(101)
    a,b=torch.randn(2,8,100,100)
    for direction in ('outgoing','incoming'):
        at,bt=[g.tiles(x if direction=='outgoing' else x.mT) for x in (a,b)]
        x,u=g.grams(at)
        y,v=g.grams(bt)
        w=basis(u+v)[0]
        ref=g.project(at,basis(x)[0],w,12)@g.project(bt,basis(y)[0],w,12).mT
        op=SharedOperator(p,H2Config(rank=12),'cpu')
        got=h2_trimul(a,b,l,p,op=op,direction=direction)
        assert float((got-ref).norm()/ref.norm())<1.e-5
        assert g.interpolate(at,basis(x)[0],w,32)<1.e-5


def test_bounds():
    rec=json.load(open('results/panel.json'))['10ZT']
    g=Grid(rec,'dual_tree',32,'cpu')
    q=torch.zeros(100,2,100,4)
    bias=torch.zeros(2,100,100)
    result=attention_bounds(g,q,q,bias)
    far=g.far[g.leaves]
    counts=np.array(result['counts'])
    assert (counts[:,:,1]==int(far.sum())*200).all() and counts[:,:,[0,2]].sum()==0
    nfar=far[:,g.leaves].sum(1).numpy()
    assert np.allclose(result['mass'],[1-np.maximum(nfar-k,0).mean()/100 for k in (8,16,32,64)])
    bias[:,far[:,g.leaves]]=-12
    assert np.all(np.array(attention_bounds(g,q,q,bias)['counts'])[:,:,0]==int(far.sum())*200)


if __name__=='__main__':
    test_fp16()
    test_shared()
    test_bounds()
