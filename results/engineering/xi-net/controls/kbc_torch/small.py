# (c) 2026 Vlad-Andrei Pomirleanu
"""Small FP32 factorizations on the current CUDA stream. Vlad-Andrei Pomirleanu."""
from pathlib import Path
from functools import lru_cache
import cupy as cp
import torch

@lru_cache(None)
def kernel(name,n,sweeps):
    code=Path(__file__).with_suffix('.cu').read_text()
    return cp.RawKernel(code,name,options=(f'-DN={n}',f'-DSWEEPS={sweeps}'))

def solve(A,sweeps=None):
    assert A.dtype==torch.float32 and not A.requires_grad
    A=A.contiguous()
    n=A.shape[-1]
    out=torch.empty_like(A)
    stream=cp.cuda.ExternalStream(torch.cuda.current_stream().cuda_stream)
    if sweeps is None:
        b=len(A)
        kernel('chol',n,1)(((b+31)//32,),(32,),(A.data_ptr(),out.data_ptr(),b),stream=stream)
        return out
    w=A.new_empty(n)
    kernel('jac',n,sweeps)((1,),(4*n,),(A.data_ptr(),w.data_ptr(),out.data_ptr()),stream=stream)
    order=torch.argsort(-w)
    return w[order],out[:,order]
