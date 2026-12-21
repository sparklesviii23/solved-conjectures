# (c) 2026 Vlad-Andrei Pomirleanu
"""Exhaustive signed subnormal readout and edge-permutation replay."""

import hashlib
import numpy as np
from omega.runtime import setup
from omega.pairs import Support, reverse_edges
from theta3.trunk import readout
from theta3.capacity import total


def patterns(o):
    h = hashlib.sha256()
    checked = 0
    for leading in range(23):
        end = 1 << (leading + 1)
        for start in range(1 << leading, end, 1 << 17):
            m = np.arange(start, min(start + (1 << 17), end), dtype=np.uint32)
            values = np.r_[m, m | np.uint32(0x80000000)]
            n = len(values)
            data = np.tile(values[:, None, None], (1, 3, 1))
            data[:, 2, 0] = 0x7F800000
            valid = np.tile(np.array([[True, True, False]]), (n, 1))
            x = o.array(data.view(np.float32))
            perm = np.arange(n * 3, dtype=np.int32)[::-1].copy()
            index = Support(None, None, None, None, o.array(perm), None)
            flipped = reverse_edges(o, x, index)
            restored = reverse_edges(o, flipped, index)
            avg = o.numpy(readout(o, restored, o.array(valid))).copy().view(np.uint32).ravel()
            reduced = o.numpy(total(o, restored[:, :1], 1)).copy().view(np.uint32).ravel()
            if (
                o.numpy(restored).tobytes() != data.tobytes()
                or o.numpy(flipped).tobytes() != data[::-1, ::-1].tobytes()
            ):
                raise ArithmeticError("Edge permutation lost a bit")
            if not np.array_equal(avg, values) or not np.array_equal(reduced, values):
                raise ArithmeticError("Subnormal loss in band " + str(leading))
            h.update(avg.tobytes())
            checked += len(values)
    if checked != 16777214:
        raise ValueError("Incomplete enumeration")
    return dict(count=checked, sha256=h.hexdigest(), band_count=23, bit_errors=0)


if __name__ == "__main__":
    import sys

    print(patterns(setup(sys.argv[1])))
