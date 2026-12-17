"""© 2026 Vlad-Andrei Pomirleanu. First frozen Pairformer pass."""
from src.frozen import run,save,spec,started
from src.audit_math import Grid,basis,spectrum,attention_bounds,ranks
import time,torch

selected=[0,5,11,23,35,47]


class Complete(Exception):
    pass


def audit(runner,data,atoms,tag,record):
    stack=runner.model.pairformer_stack
    grids={f'{order}_{b}':Grid(record,order,b) for order in ['dual_tree','2d_spectral','1d_seq','random'] for b in (32,64)}
    result=dict(n=len(record['sequence']),grids={k:dict(far=g.count,m=g.m,order=g.perm.tolist()) for k,g in grids.items()},layers={})
    handles=[]
    def mul(i,side,m,args,kwargs):
        z=args[0].reshape(result['n'],result['n'],-1)
        assert kwargs.get('mask') is None or kwargs['mask'].bool().all()
        x=m.layer_norm_in(z)
        a=(m.linear_a_g(x).sigmoid()*m.linear_a_p(x)).movedim(-1,0)
        b=(m.linear_b_g(x).sigmoid()*m.linear_b_p(x)).movedim(-1,0)
        if side=='in':
            a,b=a.mT,b.mT
        gate=m.linear_g(x).sigmoid()
        def out(a,b):
            return m.linear_z(m.layer_norm_out((a@b.mT).movedim(0,-1)))*gate
        y=out(a,b)
        ys=y.norm()
        row=result['layers'].setdefault(i,{})
        for key,g in grids.items():
            if not g.count:
                continue
            if spec.get('primary_only') and i not in selected and key!='dual_tree_32':
                continue
            cell=row.setdefault(key,{})
            at,bt=g.tiles(a),g.tiles(b)
            ag,ac=g.grams(at)
            bg,bc=g.grams(bt)
            if i in selected:
                if side=='out':
                    cell['Z']=spectrum(g.grams(g.tiles(z.movedim(-1,0)))[0])[1]
                u,cell[side+'A']=spectrum(ag)
                v,cell[side+'B']=spectrum(bg)
            else:
                u,v=basis(ag)[0],basis(bg)[0]
            w=basis(ac+bc)[0]
            errors=[]
            for r in ranks:
                yp=out(g.project(at,u,w,r),g.project(bt,v,w,r))
                errors.append(((yp-y).norm()/ys).item())
            cell[side+'Y']=errors
            del at,bt,yp

    def att(i,side,m,args,kwargs):
        if i not in selected:
            return
        assert kwargs.get('mask') is None or kwargs['mask'].bool().all()
        n=result['n']
        x=m.layer_norm(args[0].reshape(n,n,-1))
        q,k,v=m.mha._prep_qkv(x,x)
        bias=m.linear(x).movedim(-1,0)
        # Exact softmax over all keys, independent of pivot selection.
        o=torch.empty_like(q)
        for start in range(0,n,16):
            sl=slice(start,start+16)
            o[sl]=(q[sl]@k[sl].mT+bias).softmax(-1)@v[sl]
        o=m.mha._wrap_up(o.transpose(-2,-3),x).movedim(-1,0)
        for key,g in grids.items():
            if not g.count:
                continue
            cell=result['layers'][i][key]
            t=g.tiles(o)
            left,right=g.grams(t)
            u,cell[side+'O']=spectrum(left)
            v1=basis(right)[0]
            cell[side+'Q']=[g.interpolate(t,u,v1,p) for p in (12,16,24)]
            eb=(bias-bias.amax((-1,-2),keepdim=True)).exp()
            cell[side+'Bias']=spectrum(g.grams(g.tiles(eb))[0])[1]
            if key.startswith('dual_tree'):
                cell[side+'Bounds']=attention_bounds(g,q,k,bias)
            del t

    def done(i):
        if i%4==3 or i in selected:
            save(tag,result)
            print('STUDY',tag,i,time.monotonic()-started,flush=True)
        if i==47:
            raise Complete

    from functools import partial
    for i,block in enumerate(stack.blocks):
        for sub,fn,key in [(block.tri_mul_out,mul,'out'),(block.tri_mul_in,mul,'in'),
                           (block.tri_att_start,att,'start'),(block.tri_att_end,att,'end')]:
            handles.append(sub.register_forward_pre_hook(partial(fn,i,key),with_kwargs=True))
        handles.append(block.register_forward_hook(lambda m,a,o,i=i:done(i)))
    try:
        runner.predict(data)
    except Complete:
        pass
    finally:
        for h in handles:
            h.remove()


if __name__=='__main__':
    run(['10ZT','9YN7','9K9G','4V9D_1','4V9D_25'],audit,1)
