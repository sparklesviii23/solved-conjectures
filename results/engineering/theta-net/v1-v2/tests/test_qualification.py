# (c) 2026 Vlad-Andrei Pomirleanu
from scramble import scramble
from subnormal import patterns


def test_readout_all_signed_subnormals(device):
    assert patterns(device)["count"] == 2 * ((1 << 23) - 1)


def test_scrambled_targets(device):
    record = scramble(device)
    assert sum(map(len, record.values())) == 11
    for rows in record.values():
        for row in rows:
            assert row["changed_bits"] == 0 and len(set(map(tuple, row["sha256"]))) == 1
