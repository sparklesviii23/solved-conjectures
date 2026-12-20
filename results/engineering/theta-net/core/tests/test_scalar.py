# (c) 2026 Vlad-Andrei Pomirleanu
"""Scalar and length-one array equivalence at binary32 boundaries."""

import numpy as np

from omega.dyadic import decode, encode, exponent, reduce_sum


def test_scalar_codes(ops):
    o = ops
    for word in (0, 1, 0x80000001, 0x007FFFFF, 0x00800000, 0x3F800000, 0xFF7FFFFF):
        x = o.view(o.array(np.array(word, dtype=np.uint32).view(np.int32), o.i32), o.fp)
        assert x.shape == ()
        e = exponent(o, x)
        scalar = encode(o, x, e)
        vector = encode(o, x.reshape(1), e)
        assert scalar.shape == ()
        assert int(o.numpy(scalar)) == int(o.numpy(vector)[0])
        recovered = decode(o, scalar, e)
        assert recovered.shape == ()
        assert int(o.numpy(o.view(recovered, o.i32))) & 0xFFFFFFFF == word


def test_scalar_sum(ops):
    o = ops
    for a, b, expected in ((1, 2, 3), (0x007FFFFF, 1, 0x00800000), (1, 0x80000001, 0)):
        values = np.array([a, b], dtype=np.uint32).view(np.int32)
        x = o.view(o.array(values, o.i32), o.fp)
        scalar = reduce_sum(o, x)
        vector = reduce_sum(o, x.reshape(2, 1))
        assert scalar.shape == ()
        assert int(o.numpy(o.view(scalar, o.i32))) == expected
        assert int(o.numpy(o.view(vector, o.i32))[0]) == expected
