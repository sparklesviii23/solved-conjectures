"""© 2026 Vlad-Andrei Pomirleanu."""
import sys,json
from pathlib import Path
import numpy as np

sizes=[256,512,1024,2048,4096,8192,16384]
methods=['dense','h2_r12','h2_r16','h2_adaptive']
# RESULTS_V5.md, section 6 single-block table and 48-block q8 table.
m4={512:[31.9,.30],1024:[78.,.41],2048:[215.,.74],4096:[565.,1.71],8192:[1759.,4.49]}
m4stack={2048:[12400,.83],4096:[31700,1.78],8192:[99000,5.35]}


def lookup(data,gpu,method,n,dtype='float16',depth=1):
    return next((r for r in data[gpu]['rows'] if r['method']==method and r['n']==n and r['depth']==depth and r['dtype']=='torch.'+dtype),dict(status='missing'))


def fmt(row):
    if row.get('message')=='Nonfinite output':
        return 'Nonfinite'
    return f"{row['ms']:.3f} / {row['gb']:.3f}" if row['status']=='ok' else row['status']


def tables(data):
    text='''## Q4 · CUDA scaling

The table gives median CUDA-event milliseconds and peak allocated GB for a warmed FP16 outgoing block. The M4 Pro column reproduces the [v5A-fast measurements](../RESULTS_V5.md) from the M4 Pro with 24 GB unified memory. The CUDA cards are an A100-SXM4-80GB and L4 running PyTorch 2.7.1+cu128. Dense uses eager gated projections, channel-first batched matrix products and a gated residual update. These measurements do not establish the performance of a fused dense implementation. Its compressed representation, basis updates, implementation and timing backend differ. Ratios across these platforms cannot isolate a hardware effect.

| N | A100 dense | A100 r12 | A100 r16 | L4 dense | L4 r12 | L4 r16 | M4 Pro v5A-fast |
|---:|---|---|---|---|---|---|---|
'''
    for n in sizes:
        ref=' / '.join(map(str,m4[n])) if n in m4 else '—'
        text+=f'| {n} | '+' | '.join(fmt(lookup(data,g,m,n)) for g in ['A100','L4'] for m in methods[:3])+f' | {ref} |\n'
    text+='''
### Crossover and savings

Only successful pairs enter the comparisons below. OOM establishes feasibility limits for this implementation. It does not supply a denominator for a speed or memory ratio. Crossover means the first tested size with both lower median event time and lower peak allocation.

| Card | Precision | Rank | First joint win | First dense OOM | Largest compressed success |
|---|---|---|---:|---:|---:|
'''
    savings=[]
    for g in ('A100','L4'):
        for dt in ('float16','bfloat16'):
            for method in methods[1:3]:
                wins,oom,success=[],[],[]
                for n in sizes:
                    x=lookup(data,g,'dense',n,dt)
                    y=lookup(data,g,method,n,dt)
                    if x['status']=='OOM':
                        oom.append(n)
                    if y['status']=='ok':
                        success.append(n)
                    if x['status']==y['status']=='ok':
                        win=y['ms']<x['ms'] and y['gb']<x['gb']
                        if win:
                            wins.append(n)
                        savings.append(dict(gpu=g,dtype=dt,method=method,n=n,win=win,speedup=x['ms']/y['ms'],
                                            saved_GB=x['gb']-y['gb'],fraction=1-y['gb']/x['gb']))
                text+=f"| {g} | {dt} | {method[4:]} | {min(wins,default='none')} | {min(oom,default='none')} | {max(success,default='none')} |\n"
    text+="\n| GPU | Precision | N | Method | Time ratio | GB saved | Allocation reduction |\n|---|---|---:|---|---:|---:|---:|\n"
    for r in savings:
        text+=f"| {r['gpu']} | {r['dtype']} | {r['n']} | {r['method']} | {r['speedup']:.4f}× | {r['saved_GB']:.5f} | {r['fraction']:.3%} |\n"
    text+='''
### Measured roofline

The GEMM columns show TFLOPS for square 1,024 and 4,096 matrices in that order. Memory probes use 2²⁶ elements. Copy measures a near-identity scale with one read and one write. Addition counts two reads and one write.

| Device | FP16 | BF16 | FP32 | Copy GB/s | Add GB/s |
|---|---|---|---|---:|---:|
'''
    for g in ('A100','L4'):
        r=data[g]['roof']
        text+=f"| {g} | "+' | '.join(' / '.join(f"{r[f'torch.{dt}_{n}']:.3f}" for n in (1024,4096)) for dt in ('float16','bfloat16','float32'))+f" | {r['fp32_copy_GBs']:.2f} | {r['fp16_add_GBs']:.2f} |\n"
    text+='| M4 Pro | 4.06 / 6.06 | 4.07 / 5.96 | 3.75 / 5.37 | 217 | 308 |\n'
    text+='''
### Stack

Each CUDA stack chains 48 outgoing and 48 incoming updates with residuals. The table gives one synchronized elapsed measurement in milliseconds and peak allocated GB. These synthetic stacks exclude attention, diffusion and initialization. Adaptive runs include conversion to packed storage after the dense prefix. The Mac reference uses 48 individual updates with quantized near tiles and excludes compression, so it is recorded separately in the JSON.

| GPU | Precision | N | Dense | r12 | r16 | Adaptive |
|---|---|---:|---|---|---|---|
'''
    for g in ('A100','L4'):
        for dt in ('float16','bfloat16'):
            for n in sizes[3:6]:
                text+=f'| {g} | {dt} | {n} | '+' | '.join(fmt(lookup(data,g,m,n,dt,48)) for m in methods)+' |\n'
    text+='''
### Interpretation

A nonfinite output disqualifies a run. Failed runs have no reported timing or throughput.

The CUDA path stores exact near tiles and QDEIM samples for the far representation. Its fixed orthonormal cosine basis makes basis maintenance inexpensive. Near products restore omitted inner coordinates and cross terms. Full-rank and reduced-rank identities are tested against explicit products in double precision. The synthetic family A layout measures execution cost. Basis quality on RNA remains untested for this fixed-basis variant. The folding wrapper materializes full tensors and learns channel-shared bases from current inputs. Its timings cannot be inferred from these measurements.

A single adaptive update after the cutoff is rank 12. Before the cutoff it is dense. Separate late-stage timings use fresh random inputs. One-block runs use two warm-ups and ten measured trials. Throughput counts executed matrix products, including projections, with two operations per multiply-add. Lower arithmetic work can lower measured TFLOPS while reducing latency. Wall medians include synchronization. Standalone Triton near and far kernels are checked separately because they emit dense outputs.

[Full precision data, samples, roofline and memory savings](results/phase3_benchmark.json)

### Single-update detail

| GPU | Type | N | Method | Event ms | Wall ms | GB | TFLOPS |
|---|---|---:|---|---:|---:|---:|---:|
'''
    for g in ('A100','L4'):
        for r in data[g]['rows']:
            if r['depth']!=1:
                continue
            vals=' | '.join(f"{r[k]:.6f}" for k in ('ms','wall_ms','gb','tflops')) if r['status']=='ok' else fmt(r)+' | — | — | —'
            text+=f"| {g} | {r['dtype'][6:]} | {r['n']} | {r['method']} | {vals} |\n"
    Path('results/q4.md').write_text(text)
    data.update(savings=savings,M4_Pro_v5A_fast=m4,M4_Pro_v5A_fast_q8_stack=m4stack)
    Path('results/phase3_benchmark.json').write_text(json.dumps(data,indent=2))


if __name__=='__main__':
    data={gpu:json.loads((Path(f)/'bench.json').read_text()) for gpu,f in zip(('A100','L4'),sys.argv[1:])}
    tables(data)
