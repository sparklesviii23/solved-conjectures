# (c) 2026 Vlad-Andrei Pomirleanu
"""Direct numerical checks of streamed geometry, rank peeling and sparse ribbon support."""

from dataclasses import replace
from types import SimpleNamespace
import pytest
import numpy as np
from scipy.spatial.distance import cdist
from theta.model import initialize, prepare, count, forward
from theta.config import Config
from theta.flow import tile
from theta.streaming import rows
from theta.partition import inside
from theta.ribbon import decompose
from theta.fast_prep import schur
from theta.observations import schur as slow
from theta.chirality import coarse
from theta.teichmuller import junctions
from theta.plaquette_v2 import inverse, dense, relief, posterior
from theta.plaquette import extract
from theta.sparse_origami import exclusions
from patch_check import sample, measure
from hierarchy_check import oracle,hidden_entry
from certify_v2 import fused,chain,corridor,large_ribbon
from stream_check import test_stack as shear_witness
from two_scale import evaluate,rank
from words import planted


@pytest.fixture(scope="module",autouse=True)
def cache_limit(device):
    if not device.is_torch:
        device.xp.clear_cache()
        device.xp.set_cache_limit(250000000)


@pytest.mark.parametrize("m",(1,16,24,36,64,80))
def test_slot_chunk(device,m):
    x = device.zeros((3,m,32))
    assert tile(device,x,Config())==max(1,4096//m)


@pytest.mark.parametrize("n",(79,80,81,128,300,512,513,600,32768,262144))
def test_width(n):
    s = Config().layout(n)
    assert s.dense==(n<=80)
    if s.dense:
        assert s.slots==n
    else:
        assert s.slots<=36 and s.local==4 and s.p==8
        assert s.folded==(n>512)
    sections = list(rows(n,4096))
    assert sections[0].start==0 and sections[-1].stop==n
    assert all(t.stop-u.start==0 for t,u in zip(sections,sections[1:]))
    assert all(t.stop-t.start<=4096 for t in sections)


def test_control_width():
    from register import criteria
    specification = criteria()
    terms = count(initialize())
    assert terms==specification["params"]==754176
    assert 740000<=terms+sum(specification["calibration_scalars"].values())<=765000


def test_reversal(device):
    proof = shear_witness(device)
    assert proof["word_errors"]==proof["wrap_errors"]==0
    assert all(r["changed_bits"]==0 and max(r["errors"])<1.e-6 for r in proof["comparisons"])


def test_two_fused_shears(device):
    proof = fused(device)
    assert proof["terminal"]==proof["reversed"]==proof["forward"]==0
    assert max(proof["errors"])<1.e-6


@pytest.fixture(scope="module")
def row_probe(device):
    return chain(device)


@pytest.mark.parametrize("index,span",list(enumerate((64,2048,4096))))
def test_tiled_network(row_probe,index,span):
    q = row_probe["rows"][index]
    assert q["tile_rows"]==span and not any(q["bits"].values())
    assert set(q["relative"])==set(initialize()) and max(q["relative"].values())<1.e-6


@pytest.mark.parametrize("n",(81,128,131,259,600))
def test_materialized_product(device,n):
    r = oracle(device,n)
    assert r["error"]<1.e-5 and r["interpolation"]<1.e-5


@pytest.mark.parametrize("seed",(13,29,79))
def test_multidomain(device,seed):
    r = evaluate(device,seed)
    assert r["order"]==2048 and r["ratio"]>=2.5
    assert max(r["scaled_inner_products"])<1.e-5
    assert max(r["interpolation"],r["contracted"])<1.e-5


def test_rank_and_nonidentification(device):
    bound = rank(device)
    assert bound["minimum"]>2000
    assert min(bound["product"][k] for k in ("numerical_lower","exact_lower"))>2000
    z = hidden_entry()
    assert z["same_samples"] and z["product_gap"]>0


@pytest.mark.parametrize("n,k",[(64,4),(513,8),(2048,8)])
def test_pivots(n,k):
    x = np.random.default_rng(n).standard_normal((n,48),dtype=np.float32)
    assert np.array_equal(schur(x,k),slow(x,k))


@pytest.mark.parametrize("n",(301,512,1024,10000))
def test_nested_corridor(n):
    r = corridor(n)
    assert r["genus"]==0 and r["span"]==n-55 and r["rungs"]==18
    assert r["median"]<25.
    if n==10000:
        assert r["span"]>9900


@pytest.mark.parametrize("n",(301,512))
def test_dense_ribbon_endpoint(device,n):
    b = prepare(planted(n),"R1")
    assert b["prior"].shape==(n,n)
    ans = forward(device,device.convert(initialize()),device.convert(b),-5.3)
    device.finite(ans)
    assert ans["sheets"].shape==(4,n,3)


@pytest.mark.parametrize("n",(513,600,32768))
def test_sparse_ribbon(device,n):
    r = large_ribbon(device,n)
    assert r["slots"]==16 and np.isfinite(r["seam"]).all()
    assert r["shapes"]["output.sheets"]==[4,n,3]
    assert not any(sum(int(v)>=n for v in dim)>1 for dim in r["shapes"].values())
    if n==32768:
        assert max(r["seam"])<8.


def test_shared_endpoints(device):
    r = measure(device)
    assert r["sheet"]==1 and max(r["distances"])<8. and min(r["initial"])>16.
    assert r["energies"][1]<r["energies"][0]


@pytest.mark.parametrize("seed",(0,1,7))
def test_three_cofactors(device,seed):
    z = np.random.default_rng(seed).standard_normal((4,3,7),dtype=np.float32)
    h = z@z.swapaxes(1,2)+.08*np.eye(3,dtype="f")
    trial = device.numpy(inverse(device,device.array(h)))
    assert np.max(abs(h@trial-np.eye(3)))<1.e-5


def test_posterior_and_relief(device):
    o = device
    b,x,p,d0,d1,conf = o.convert(sample())
    h = o.xp.log(p)-o.xp.log1p(-p)+5.3
    order,_ = extract(o,h,b)
    dip = dense(o,b,order,d1,h)
    wt = o.numpy(dip.posterior)
    assert np.count_nonzero(wt)==4 and np.all(wt[wt>0]==.25)
    assert np.allclose(o.numpy(dip.columns).sum(1),0)
    assert np.all(np.linalg.eigvalsh(o.numpy(dip.hessian))>0)
    mask = o.numpy(relief(o,b,dip))
    assert not mask[0].any()
    assert np.all(mask[1:,:7]==1.) and not mask[1:,7:15].any()


@pytest.mark.parametrize("n",(64,85))
def test_single_stem_with_free_arcs(n):
    body = np.repeat([-4,-3,-2,0],[10,12,n-28,6])
    ref = np.random.default_rng(n).standard_normal((n,3)).astype("f")
    w,indices,ok = coarse(SimpleNamespace(body=body),ref)
    assert not ok.any() and np.array_equal(w,np.eye(n))


def test_collinear_stems():
    body = np.repeat([-1,0,1,2,3],12)
    z = np.repeat(np.arange(len(body))[:,None],3,1).astype("f")
    assert not coarse(SimpleNamespace(body=body),z)[2].any()
    z[body==3,1] += 12
    assert coarse(SimpleNamespace(body=body),z)[2].any()


def test_linker():
    mate = np.full(64,-1,np.int32)
    for start in (2,19):
        for k in range(3):
            i,j = start+k,start+15-k
            mate[i],mate[j] = j,i
    g = decompose(mate)
    assert not junctions(g,1)
    seams = junctions(g,2)
    assert len(seams)==1 and seams[0].gap==2 and abs(np.diff(seams[0].opposite)[0])>=12


@pytest.mark.parametrize("seed",(2,15))
def test_cell_pairs(seed):
    x = np.random.default_rng(seed).uniform(-9,9,size=(4,117,3)).astype("f")
    f,en,stats = exclusions(x)
    for t,z in enumerate(x):
        d = np.sqrt(cdist(z,z)**2+1.e-6)
        pair = np.triu(d<3.6,2)
        assert stats[t,0]==pair.sum()
        assert np.allclose(f[t].sum(0),0.,atol=2.e-5)
        assert np.isclose(en[t],np.sum((3.6-d[pair])**2),rtol=2.e-5)


def test_target_scrambling(device):
    from theta_scramble import scramble
    data = scramble(device,extended=True)
    assert sum(map(len,data.values()))==18
    for rows_ in data.values():
        for q in rows_:
            assert q["changed_bits"]==0 and len(set(map(tuple,q["sha256"])))==1


@pytest.mark.parametrize("kind,n",[("random",301),("alternating",521),("planted",10000),
                                  ("planted",32768),("repeated",1024),("monomer",4207)])
def test_corridor_predecessors(kind,n):
    from theta.partition import _inside
    word = np.random.default_rng(n).integers(4,size=n,dtype=np.uint8)
    if kind=="alternating":
        word = (np.arange(n)%2)*3
    if kind=="planted":
        word = planted(n)["feats"].argmax(1)
    if kind=="repeated":
        word = np.resize([0]*23+[3]*23+[1]*31+[2]*31,n)
    if kind=="monomer":
        word = np.zeros(n,np.uint8)
    fast = _inside(word)
    ref = _inside(word,reference=True)
    for k in ("p","open","mates","mass","far"):
        assert getattr(fast,k).tobytes()==getattr(ref,k).tobytes()
    assert fast.log_z==ref.log_z and fast.log_mode==ref.log_mode
    assert fast.statistics==ref.statistics
    assert decompose(fast.mates).genus==0


def test_free_end_chain():
    from theta.teichmuller import weld,Seam
    blocks = [np.array([[2*k,2*k+1]]) for k in range(8)]
    def seam(i,j):
        return Seam((0,1),(3,7),((i,1),(j,0)),1)
    seams = [seam(1,2),seam(3,4),seam(0,1),seam(4,0),seam(2,3),
             seam(4,5),seam(6,7),seam(5,6),seam(7,3)]
    result,pieces = weld(blocks,seams)
    assert len(result)==7 and len(pieces)==1
    assert sorted(pieces[0].ravel())==list(range(16))


@pytest.mark.parametrize("n",(513,600,1025))
def test_pivots_on_final_ribbon_basis(n):
    b = prepare(planted(n),"R1")
    assert np.array_equal(schur(b["node"],8),b["piv"])
    assert not np.any(b["free"][b["piv"]])
    for k,row in enumerate(b["lp"]):
        valid = b["lv"][k]
        piv = row[valid]
        assert np.all(piv//64==k) and np.all(b["free"][piv])
        assert len(piv)==len(np.unique(piv))


@pytest.mark.parametrize("n",(129,193))
def test_singleton_leaf_and_flat_derivative(device,n):
    from compare import capture
    from scaledata import make
    e = make(n)
    y = device.array(np.random.default_rng(n).standard_normal((n,3),dtype=np.float32))
    w = initialize(0)
    for count_ in (0,4):
        cfg = replace(Config(),local_pivots=count_)
        b = device.convert(prepare(e,"A",cfg))
        one = capture(device,b,w,y,-3.,cfg)
        two = capture(device,b,w,y,-3.,cfg)
        assert all(np.isfinite(v).all() and v.tobytes()==two[k].tobytes() for k,v in one.items())



def test_sparse_index_certificate(device):
    from compare import capture
    from theta.model import preprocess
    b = preprocess(device,planted(600),"R1")
    j = np.arange(600,dtype=np.float32)
    y = device.array(np.column_stack((6*np.sin(.29*j),6*np.cos(.29*j),.02*j)))
    states = capture(device,b,initialize(),y,-5.30)
    assert states["columns"].dtype==np.int32
    assert np.array_equal(states["columns"],device.numpy(b["col"]))
    assert 0<=states["columns"].min()<=states["columns"].max()<600


def test_projected_schur(device):
    o = device
    b,x,p,d0,d1,conf = o.convert(sample())
    h = o.xp.log(p)-o.xp.log1p(-p)+5.3
    order,_ = extract(o,h,b)
    # The admissible subspace consists of paired site translations.
    a = np.repeat(np.eye(12,dtype="f"),2,axis=0)
    inv = a@a.T*.5
    b.update(contour=(None,None,None,o.array(inv)),closure=.85,closure_ridge=.05)
    dip = dense(o,b,order,d1,h)
    col = o.numpy(dip.columns).astype(float)
    expected = col.transpose(0,2,1)@inv@col+.05*np.eye(3)
    extension = o.numpy(dip.extension)
    assert np.max(abs(o.numpy(dip.hessian)-expected))<1.e-6
    assert np.max(abs(extension@expected-inv@col))<1.e-6
    assert np.array_equal(extension[:,::2],extension[:,1::2])
    assert not np.any(extension[0])


def test_conditional_pair_basis():
    from theta.contact_prior import design
    from theta.holonomy import propose
    cfg = replace(Config(),read_all=True)
    e = planted(301)
    b = prepare(e,"R1",cfg)
    v = propose(e["feats"][:,:4].argmax(1),cfg)
    i,j = np.nonzero(np.triu(b["active"],12))
    z,_ = design(v,b["initial"],b["other"],i,j)
    assert z.shape==(len(i),315) and np.isfinite(z).all()
    assert np.array_equal(b["represented"],b["active"] & (b["lookup"]<301*b["layout"].slots))
    assert np.any(b["active"]&~b["represented"])
    assert np.array_equal(b["intensity"],b["intensity"].T)

