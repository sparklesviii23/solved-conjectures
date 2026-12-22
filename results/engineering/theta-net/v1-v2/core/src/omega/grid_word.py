# (c) 2026 Vlad-Andrei Pomirleanu
"""Inspect the least positive binary32 input under the selected implementation."""

import argparse
import json

import numpy as np

from omega.dyadic import decode, encode, exponent
from omega.runtime import info, setup


def measure(device):
    o = setup(device)
    x = o.view(o.array(np.array([1], np.int32), o.i32), o.fp)
    e = exponent(o, x)
    code = encode(o, x, e)
    restored = decode(o, code, e)
    return dict(
        info=info(o),
        word=int(o.numpy(o.view(x, o.i32))[0]),
        exponent=int(o.numpy(e)),
        bits=30,
        code=int(o.numpy(code)[0]),
        output_word=int(o.numpy(o.view(restored, o.i32))[0]),
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("engine", choices=("cpu", "mlx", "metal", "cuda"))
    print(json.dumps(measure(p.parse_args().engine), allow_nan=False))
