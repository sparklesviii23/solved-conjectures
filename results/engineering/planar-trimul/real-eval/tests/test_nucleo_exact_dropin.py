"""© 2026 Vlad-Andrei Pomirleanu. Run on L4, then check with local USalign."""
import json
from pathlib import Path
import sys


def fp16_pass(diagnostic):
    return diagnostic['relative_fro'] < 5e-3 or diagnostic.get('max_ulp',float('inf')) <= 1


def run():
    import copy
    import hashlib
    import random
    import numpy as np
    import torch
    from runner import predict_rna as runner
    from src.nucleo_planar_wrapper import install, geometry, PlanarTriMul
    record = json.load(open('pairs.json'))
    layout, plan = geometry(record)
    assert layout.n == 100 and plan.far.any()
    info = dict(seed=101, b=32, rank=32, far=int(plan.far.sum()), single={}, noise={}, diagnostics={})
    batches = runner.reseeded_batches
    predict = runner.NucleoInferenceRunner.predict

    def capture(*args, **kw):
        for batch in batches(*args, **kw):
            atoms = batch[0][1]
            info['indices'] = np.flatnonzero(atoms.atom_name == "C1'").tolist()
            assert len(info['indices']) == 100
            yield batch

    @torch.no_grad()
    def paired(self, data):
        model = self.model
        stack = model.pairformer_stack
        assert len(stack.blocks) == 48 and not model.training
        info['steps'] = int(self.configs.sample_diffusion.N_step)
        probes = {}
        def probe(m, args, kw):
            probes[m._outgoing] = (m, args[0].clone(), kw.get('mask'))
        handles = [m.register_forward_pre_hook(probe, with_kwargs=True)
                   for m in (stack.blocks[0].tri_mul_out, stack.blocks[0].tri_mul_in)]
        zs = []
        def save_z(m, args, out):
            zs.append(out[1].detach().cpu().clone())
        stack.register_forward_hook(save_z)
        randn = torch.randn
        def trace(*args, **kwargs):
            t = randn(*args, **kwargs)
            frame = sys._getframe(1)
            if frame.f_code.co_name == '_chunk_sample_diffusion' and arm not in info['noise']:
                info['noise'][arm] = hashlib.sha256(t.cpu().numpy().tobytes()).hexdigest()
            return t

        for arm in ('stock_dense','h2_exact'):
            if arm == 'h2_exact':
                install(model, record, arm)
                assert sum(isinstance(m, PlanarTriMul) for m in stack.modules()) == 96
            random.seed(101)
            np.random.seed(101)
            torch.manual_seed(101)
            zs.clear()
            torch.randn = trace
            try:
                prediction = predict(self, copy.deepcopy(data))
            finally:
                torch.randn = randn
            coords = prediction['coordinate'].reshape(-1,3)[info['indices']].cpu().float().numpy()
            np.save('out/'+arm+'.npy', coords)
            if arm == 'stock_dense':
                for handle in handles:
                    handle.remove()
                reference = zs.copy()
                assert len(probes) == 2
                for direction, (m,z,mask) in probes.items():
                    op = PlanarTriMul(m, layout, plan, 32).eval()
                    for half in (False, True):
                        with torch.autocast('cuda', dtype=torch.float16, enabled=half):
                            stock = m(z.clone(), mask=mask, triangle_multiplicative='torch')
                            result = op(z.clone(), mask=mask)
                        key = ('out' if direction else 'in') + ('_fp16' if half else '_fp32')
                        diff = (stock.float()-result.float()).abs()
                        info['single'][key] = diff.max().item()
                        def ordered(t):
                            n = t.contiguous().view(torch.int16).int()
                            return torch.where(n<0,-32768-n,n)
                        worst = diff.flatten().argmax()
                        info['diagnostics'][key] = dict(
                            count=diff.numel(), unequal=(diff>0).sum().item(),
                            exceedances=(diff >= (.005 if half else .0001)).sum().item(),
                            stock=stock.flatten()[worst].item(), h2=result.flatten()[worst].item(),
                            relative_fro=(diff.norm()/stock.float().norm()).item(),
                            dtype=str(stock.dtype))
                        if half:
                            assert stock.isfinite().all() and result.isfinite().all()
                            info['diagnostics'][key]['max_ulp'] = (ordered(stock)-ordered(result)).abs().max().item()
            else:
                assert len(zs) == len(reference) > 0
                info['z48_max_abs'] = [(a-b).abs().max().item() for a,b in zip(reference,zs)]
                info['dtype'] = str(zs[-1].dtype)
                Path('out/metrics.json').write_text(json.dumps(info, indent=2))
                print('STUDY',info['single'],info['z48_max_abs'])
                raise SystemExit(0)

    runner.reseeded_batches = capture
    runner.NucleoInferenceRunner.predict = paired
    sys.argv[1:] = ('--use_wandb False --input_json_path 10ZT.json --dump_dir scratch '
                    '--load_checkpoint_dir release_data/checkpoints --model_name nucleo_post_casp '
                    '--seeds 101 --sample_diffusion.N_sample 1 --ranking.top_n 1 --ranking.rank_by plddt '
                    '--triangle_multiplicative torch --triangle_attention torch --dtype fp32 --enable_tf32 False').split()
    runner.run()


def evaluate(folder):
    import numpy as np
    import subprocess
    import re
    seq = json.load(open('results/pairs.json'))['sequence']
    metrics = json.loads((folder/'metrics.json').read_text())
    files = []
    for arm in ('h2_exact','stock_dense'):
        xyz = np.load(folder/(arm+'.npy'))
        assert xyz.shape == (100,3) and np.isfinite(xyz).all()
        file = folder/(arm+'.pdb')
        file.write_text(''.join(f"ATOM  {i:5d}  C1'   {nt} A{i:4d}    {x:8.3f}{y:8.3f}{z:8.3f}  1.00  0.00           C\n"
                                for i,(nt,(x,y,z)) in enumerate(zip(seq,xyz),1))+'TER\nEND\n')
        files.append(file)
    raw = subprocess.check_output(['../nucleo-crack/external/USalign', *files, '-mol','RNA','-atom'," C1'"], text=True)
    (folder/'alignment.txt').write_text(raw)
    scores = list(map(float,re.findall(r'TM-score=\s+([0-9.]+)',raw)))
    assert len(scores) >= 2 and raw.count('100 residues') >= 2, raw
    metrics['tm'] = min(scores[:2])
    checks = gate_checks(metrics)
    metrics.update(fp16_rule='relative Frobenius < 0.005 or maximum binary16 ULP distance <= 1',checks=checks, passed=all(checks.values()), folder=str(folder))
    Path('results/gate.json').write_text(json.dumps(metrics,indent=2))
    print(checks)
    return metrics


def gate_checks(metrics):
    noise = metrics['noise']
    checks = dict(noise=noise['stock_dense']==noise['h2_exact'], tm=metrics['tm']>=.999,
                  z48=metrics['dtype']=='torch.float32' and metrics['z48_max_abs'][-1]<1e-3,
                  **{k:fp16_pass(metrics['diagnostics'][k]) if k.endswith('16') else v < .0001 for k,v in metrics['single'].items()})
    assert len(checks)==7
    return checks


def test_exact_dropin():
    """Recheck recorded metrics locally. The script entry point measures fresh coordinates."""
    metrics = json.loads((Path(__file__).resolve().parents[1]/'results/gate.json').read_text())
    checks = gate_checks(metrics)
    assert checks == metrics['checks'] and all(checks.values())


if __name__ == '__main__':
    if len(sys.argv)>1:
        assert evaluate(Path(sys.argv[1]))['passed']
    else:
        run()
