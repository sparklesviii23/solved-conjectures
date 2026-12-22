# (c) 2026 Vlad-Andrei Pomirleanu
"""Independent integer oracles for the full-exponent grid revision."""

import numpy as np
import pytest

from omega.dyadic import decode, encode, exact_sum, exponent, reduce_sum, segment_sum


def words(o, source):
    return o.view(o.array(np.array(source, dtype=np.uint32).view(np.int32), o.i32), o.fp)


def raw(o, values):
    return o.numpy(o.view(values, o.i32)).view(np.uint32)


def grid(word, e, bits):
    """Truncate the exact signed significand times its binary scale."""
    word = int(word)
    biased = (word >> 23) & 255
    assert biased < 255
    mag = (word & 8388607) | (8388608 if biased else 0)
    power = max(1, biased) - 150 + bits - e
    code = mag << power if power >= 0 else mag >> -power
    return -code if word >> 31 else code


def rounded(value, power):
    """Single rounding from a Python integer, with no intermediate float."""
    value = int(value)
    sign = (1 << 31) if value < 0 else 0
    m = abs(value)
    drop = max(0, m.bit_length() - 24, -149 - power)
    q, remainder = divmod(m, 1 << drop)
    q += 2 * remainder > (1 << drop) or (2 * remainder == (1 << drop) and q % 2 == 1)
    if q == 0:
        return sign
    top = q.bit_length() - 1
    unbiased = top + power + drop
    if unbiased < -126:
        return sign | (q << (power + drop + 149))
    if unbiased > 127:
        return sign | 0x7F800000
    normalized = q << (23 - top) if top <= 23 else q >> (top - 23)
    return sign | ((unbiased + 127) << 23) | (normalized & 0x7FFFFF)


def test_all_nonzero_subnormal_patterns(ops):
    # A separate exponent for each band exercises every admissible shift.
    o = ops
    count = 0
    for leading in range(23):
        limit = 1 << (leading + 1)
        for start in range(1 << leading, limit, 1 << 17):
            m = np.arange(start, min(start + (1 << 17), limit), dtype=np.uint32)
            source = np.stack((m, m | 0x80000000))
            x = words(o, source)
            e = exponent(o, x)
            assert int(o.numpy(e)) == leading - 148
            q = encode(o, x, e)
            codes = m.astype(np.int64) << (29 - leading)
            np.testing.assert_array_equal(o.numpy(q), np.stack((codes, -codes)))
            np.testing.assert_array_equal(raw(o, decode(o, q, e)), source)
            count += source.size
    assert count == 2 * ((1 << 23) - 1)


@pytest.mark.parametrize("bits", [1, 7, 23, 24, 30])
def test_exponent_boundaries(ops, bits):
    o = ops
    for e in (-148, -143, -130, -127, -126, -125, -124, -119, -24, 0, 1, 63, 128):
        hi = (1 << (e + 149)) - 1 if e <= -126 else ((e + 127) << 23) - 1
        u = np.array([0, 1, hi // 4, hi // 2, hi - 1, hi], np.uint32)
        source = np.concatenate((u, u | 0x80000000))
        x = words(o, source)
        block = exponent(o, x)
        assert int(o.numpy(block)) == e
        codes = [grid(w, e, bits) for w in source]
        q = encode(o, x, block, bits)
        np.testing.assert_array_equal(o.numpy(q), codes)
        expected = [rounded(code, e - bits) for code in codes]
        np.testing.assert_array_equal(raw(o, decode(o, q, block, bits)), expected)


def test_halfway_even_and_carry(ops):
    o = ops
    magnitudes = {0, 1, 2, 3, 5, 7, 0x7FFFFF, 0x800000, (1 << 63) - 1}
    for top in (23, 24, 29, 30, 31, 32, 39, 50, 53, 54, 60, 62):
        for center in (1 << top, (1 << top) + (1 << (top - 24)) if top >= 24 else 1 << top):
            magnitudes.update((center - 1, center, center + 1))
    for k in (1, 2, 10, 25, 29):
        for n in (0, 1, 2, 8388606, 8388607):
            half = (n << k) + (1 << (k - 1))
            magnitudes.update((half - 1, half, half + 1))
    values = np.array(sorted(magnitudes | {-v for v in magnitudes}), dtype=np.int64)
    state = o.array(values, o.i64)
    for e in (-148, -144, -129, -121, -120, -119, -118, -100, -96, 1, 96, 127, 128):
        result = decode(o, state, o.array(e, o.i32))
        expected = np.array([rounded(v, e - 30) for v in values], dtype=np.uint32)
        np.testing.assert_array_equal(raw(o, result), expected)


def test_subnormal_star_and_segment(ops):
    o = ops
    counts = np.array([[1, 3, 1], [1, -3, 7], [5, -2, -8], [-9, 0, 1]], dtype=np.int64)
    for scale in (1, 257, 900000):
        z = counts * scale
        source = np.abs(z).astype(np.uint32) | ((z < 0).astype(np.uint32) << 31)
        x = words(o, source)
        expected = np.array([rounded(v, -149) for v in z.sum(0)], np.uint32)
        np.testing.assert_array_equal(raw(o, reduce_sum(o, x, 0)), expected)
        np.testing.assert_array_equal(raw(o, exact_sum(o, x, 0)), expected)
        star = reduce_sum(o, x.reshape(1, *x.shape), axis=1)
        np.testing.assert_array_equal(raw(o, star)[0], expected)
        ids = np.array([2, 0, 2, 2], dtype=np.int32)
        expected = np.array(
            [[rounded(v, -149) for v in z[ids == i].sum(0)] for i in range(4)], np.uint32
        )
        out = segment_sum(o, x, o.array(ids, o.index), 4)
        np.testing.assert_array_equal(raw(o, out), expected)


@pytest.mark.parametrize("width", [0, 31])
def test_reject_unsupported_width(ops, width):
    o = ops
    x = words(o, [[1]])
    with pytest.raises(ValueError):
        reduce_sum(o, x, 1, width)
    with pytest.raises(ValueError):
        segment_sum(o, x, o.array([0], o.index), 1, width)
    with pytest.raises(ValueError):
        decode(o, o.array([1], o.i64), o.array(-148, o.i32), width)
