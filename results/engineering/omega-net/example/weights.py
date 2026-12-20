"""Read the fitted A parameters in the canonical model order."""

import hashlib
from pathlib import Path

import numpy as np


def load_weights(template, path, expected):
    path = Path(path)
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError("Checkpoint digest changed")
    result = {}
    with np.load(path, allow_pickle=False) as arrays:
        if set(template) != set(arrays.files):
            raise ValueError("Checkpoint keys differ")
        for key, ref in template.items():
            value = arrays[key]
            if value.shape != ref.shape or value.dtype != ref.dtype or not np.isfinite(value).all():
                raise ValueError("Checkpoint shape, type or value invalid for " + key)
            result[key] = value
    return result
