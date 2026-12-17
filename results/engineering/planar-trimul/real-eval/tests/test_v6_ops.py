"""© 2026 Vlad-Andrei Pomirleanu."""
import torch,json
from src.audit_math import Grid
from src.v6_real_ops import Product,promote
from src.v6_fb import shared


def test_dc():
    torch.manual_seed(101)
    g=Grid(json.load(open('results/pairs.json')),'dual_tree',32,'cpu')
    a,b=torch.randn(2,8,100,100,dtype=torch.double)
    op=Product(a,b,g).fit(g.far)
    f=promote(g.far,op.score(16),2)
    assert not f.any()
    torch.testing.assert_close(op.fit(f).result(16),a@b.mT)
    assert op.fit(g.far).result(16).isfinite().all()


def test_shared_all():
    q,k,v=torch.randn(3,8,2,8,16)*.2
    bias=torch.randn(2,8,8)
    torch.testing.assert_close(shared(q,k,v,bias,8),(q@k.mT+bias).softmax(-1)@v,atol=2e-6,rtol=2e-5)


def test_grouped_balancing():
    from src.v6_real_ops import factors
    torch.manual_seed(101)
    a,b=torch.randn(2,3,8,24,12,dtype=torch.float64)
    ga,gb=a.mT@a,b.mT@b
    _,_,left,right=factors((ga,ga),(gb,gb),True)
    y=a@b.mT
    for rank in [4,8,12]:
        approx=(a@left[...,:rank])@(b@right[...,:rank]).mT
        expected=torch.linalg.svdvals(y)[...,rank:].norm(dim=-1)
        torch.testing.assert_close((approx-y).norm(dim=(-1,-2)),expected,atol=1.e-9,rtol=1.e-8)


def test_promotion_preserves_protected_edges():
    far=~torch.eye(6,dtype=torch.bool)
    far[0,2]=far[2,0]=False
    score=torch.arange(36).reshape(6,6)
    new=promote(far,score,1)
    assert torch.equal(new,new.T) and not (new&~far).any()
    assert int(far.sum()-new.sum())==12
    assert not new[4,5]


def test_gate_receipt():
    from pathlib import Path
    record=json.loads(Path('results/v6_gate.json').read_text())
    assert record['rank']==record['b']==32 and record['fermions']==100
    assert record['passed'] and record['tm']==1.
    assert max(record['single'].values())<1.e-4
    assert max(record['z48_max_abs'])<1.e-4 and len(record['z48_max_abs'])==10
    assert min(record[k+'_calls'] for k in ('Attention','Multiply'))>=960
    assert len(set(record['noise'].values()))==1


def test_v6_data():
    from v6_summary import read
    d=read('v6_summary')
    assert len(d['audit'])==42
    for name,row in d['audit'].items():
        assert len(row['per_target'])==(5 if name.startswith('32/') else 4)
    assert abs(d['audit']['32/12/g1']['mean'][2]-.19424)<.00001
    assert len(d['attention'])==36
    assert all(v['n']==30 for v in d['attention'].values())
    rows=[r for group in d['bench'].values() for r in group if 'method' in r]
    assert len(rows)==11 and all(r['peel']['finite'] for r in rows)
    assert sum(isinstance(r['fp32_error'],float) for r in rows)==6
    archived=read('phase2_folding')['runs']
    runs=read('v6_fold_noise')
    assert len(read('v6_scores'))==105
    assert len(runs)==6 and sum(map(len,runs.values()))==21
    for tag,group in runs.items():
        assert all(r==archived[tag]['stock_dense']['initial_noise'] for r in group.values())
