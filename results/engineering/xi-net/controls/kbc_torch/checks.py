# (c) 2026 Vlad-Andrei Pomirleanu
"""Vlad-Andrei Pomirleanu."""
import torch

def finite(x):
    if isinstance(x,torch.Tensor) and x.is_floating_point():
        torch._assert_async(torch.isfinite(x).all(),"Nonfinite tensor")
    elif isinstance(x,dict):
        for v in x.values(): finite(v)
    elif isinstance(x,(tuple,list)):
        for v in x: finite(v)
    return x
