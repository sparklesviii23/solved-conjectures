"""© 2026 Vlad-Andrei Pomirleanu. Single-use v6 experiments."""
import json,sys,time,copy,hashlib
from pathlib import Path
import numpy as np
import torch
from src.frozen import run,save,seed,spec,started
from src.v6_real_ops import Product,Policy,promote,install_v6
from src.audit_math import Grid

targets=['10ZT','9YN7','9K9G','4V9D_1','4V9D_25']
arms=['v6_hankel_g8_r16','v6_wormhole_r16','v6_reverse_wormhole']


def folding(runner,data,atoms,tag,record):
    from nucleo.data.utils import save_structure_cif
    results={}
    for arm in spec.get('arms',arms):
        policy=Policy(record,None if arm==arms[0] else 24)
        rank=(lambda i:12 if i<24 else 24) if arm==arms[2] else 16
        extra={}
        if spec.get('combined'):
            from src.v6_fb import proxy64
            extra=dict(count=64,method=proxy64)
            arm='combined'
        install_v6(runner.model,record,rank,policy,**extra)
        seed()
        hashes=[]
        randn=torch.randn
        def trace(*a,**kw):
            t=randn(*a,**kw)
            f=sys._getframe(1)
            if f.f_code.co_name=='_chunk_sample_diffusion' and 'x_l' not in f.f_locals:
                hashes.append(hashlib.sha256(t.cpu().numpy().tobytes()).hexdigest())
            return t
        torch.randn=trace
        try:
            pred=runner.predict(copy.deepcopy(data))
        finally:
            torch.randn=randn
        xyz=pred['coordinate'].cpu().reshape(5,-1,3)
        assert hashes==spec['noise'][tag], ('noise mismatch',tag,hashes)
        assert xyz.isfinite().all(), ('nonfinite coordinates',tag)
        for draw,pos in enumerate(xyz):
            save_structure_cif(atoms,pos,f'out/{tag}_{arm}_{draw}.cif',data['entity_poly_type'],tag)
        results[arm]=dict(initial_noise=hashes,far=policy.grid.count,
                          remaining=[int(v.sum()) for v in policy.maps.values()])
        save(tag,results)
        print('STUDY',tag,arm,time.monotonic()-started,flush=True)
        del pred,xyz


class Done(Exception):
    pass


def audit(runner,data,atoms,tag,record):
    from functools import partial
    grids=[Grid(record,'dual_tree',b) for b in (32,64)]
    maps={}
    results=dict(far={g.b:g.count for g in grids},rows=[])
    handles=[]
    def mul(i,side,m,args,kwargs):
        n=grids[0].n
        x=m.layer_norm_in(args[0].reshape(n,n,-1))
        a=(m.linear_a_g(x).sigmoid()*m.linear_a_p(x)).movedim(-1,0)
        b=(m.linear_b_g(x).sigmoid()*m.linear_b_p(x)).movedim(-1,0)
        if side=='in':
            a,b=a.mT,b.mT
        gate=m.linear_g(x).sigmoid()
        def out(y):
            return m.linear_z(m.layer_norm_out(y.movedim(0,-1)))*gate
        y=out(a@b.mT)
        denom=y.norm()
        for g in grids:
            if not g.count:
                continue
            def emit(name,op,r):
                err=(out(op.result(r))-y).norm()/denom
                results['rows'].append([i,side,g.b,r,name,float(err),int(op.far.sum())])
            for balanced in (False,True):
                op=Product(a,b,g,balanced)
                for groups in ([8] if balanced else [1,8]):
                    op.fit(g.far,groups)
                    for r in (12,16,24):
                        emit('hankel' if balanced else 'g'+str(groups),op,r)
                if balanced:
                    for r in (12,16,24):
                        if i in (20,24):
                            op.fit(g.far)
                            score=op.score(r)
                            for alpha in (1,2):
                                maps[g.b,side,r,i,alpha]=promote(g.far,score,alpha)
                        for switch in (20,24):
                            if i>=switch:
                                for alpha in (1,2):
                                    f=maps[g.b,side,r,switch,alpha]
                                    emit(f'w{switch}_{alpha}',op.fit(f),r)
                del op
    def att(i,side,m,args,kwargs):
        if i in (0,5,11,23,35,47):
            from src.v6_fb import audit_layer
            results['rows'].append([i,side,audit_layer(m,args[0])])
    def done(i):
        if i%4==3 or i in (0,5):
            save(tag,results)
            print('STUDY',tag,i,time.monotonic()-started,flush=True)
        if i==47:
            raise Done
    for i,block in enumerate(runner.model.pairformer_stack.blocks):
        names=[('tri_mul_out','out'),('tri_mul_in','in')] if spec['mode']=='audit' else [('tri_att_start','start'),('tri_att_end','end')]
        for name,side in names:
            handles.append(getattr(block,name).register_forward_pre_hook(partial(mul if 'mul' in name else att,i,side),with_kwargs=True))
        handles.append(block.register_forward_hook(lambda m,a,o,i=i:done(i)))
    try:
        runner.predict(data)
    except Done:
        pass
    finally:
        for h in handles:
            h.remove()


if __name__=='__main__':
    if spec['mode']=='bench':
        from src.v6_bench import benchmark
        benchmark(spec)
    elif spec['mode']=='fold':
        run(['10ZT','11EH','9G4Q','9G4R','9YN7','9K9G'],folding,5)
    else:
        run(targets,audit,1)
