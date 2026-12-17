"""© 2026 Vlad-Andrei Pomirleanu. Matched draws from frozen Nucleo."""
import copy,sys,hashlib,time
import numpy as np
import torch
from src.frozen import run,save,seed,spec,started
from src.nucleo_planar_wrapper import install,PlanarTriMul
from src.shared import SharedOperator
from nucleo.data.utils import save_structure_cif


def folding(runner,data,atoms,tag,record):
    model=runner.model
    stack=model.pairformer_stack
    arms=['stock_dense','h2_r16','h2_r12','h2_r8','h2_adaptive']
    if tag=='10ZT':
        arms.insert(1,'h2_exact')
    refs={}
    results={}
    for arm in arms:
        mode='h2_r' if arm.startswith('h2_r') else arm
        rank=int(arm[4:]) if mode=='h2_r' else 12
        plan=install(model,record,'dense' if arm=='stock_dense' else mode,rank=rank,early=spec['early'])
        if mode in ('h2_r','h2_adaptive'):
            for mod in stack.modules():
                if isinstance(mod,PlanarTriMul):
                    mod.op=SharedOperator(mod.plan,mod.cfg,runner.device)
        seed()
        drift=[]
        hashes=[]
        calls=[0]
        def observe(m,args,out):
            idx=calls[0]%48
            calls[0]+=1
            if calls[0]<=48*(model.N_cycle-1):
                return
            z=out[1]
            if arm=='stock_dense':
                refs[idx]=z.cpu().clone()
            else:
                ref=refs[idx].to(z.device)
                drift.append(float((z-ref).norm()/ref.norm()))
        hooks=[block.register_forward_hook(observe) for block in stack.blocks]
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
            for hook in hooks:
                hook.remove()
        xyz=pred['coordinate'].cpu().reshape(5,-1,3)
        assert hashes and calls[0]==48*model.N_cycle and xyz.isfinite().all()
        if arm!='stock_dense':
            assert hashes==results['stock_dense']['initial_noise'] and len(drift)==48
        for draw,pos in enumerate(xyz):
            save_structure_cif(atoms,pos,f'out/{tag}_{arm}_{draw}.cif',data['entity_poly_type'],tag)
        np.save(f'out/{tag}_{arm}.npy',xyz.numpy())
        results[arm]=dict(initial_noise=hashes,drift=drift,steps=int(runner.configs.sample_diffusion.N_step),
                          cycles=int(model.N_cycle),far=int(plan.far.sum()),early=spec['early'])
        save(tag,results)
        print('STUDY',tag,arm,time.monotonic()-started,flush=True)
        del pred,xyz


if __name__=='__main__':
    run(['10ZT','11EH','9G4Q','9G4R','9YN7','9K9G'],folding,5)
