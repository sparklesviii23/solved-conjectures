# (c) 2026 Vlad-Andrei Pomirleanu
"""Partition assignments require the same verified inventory as coordinate records."""

import pytest
import seal
from inputs import ASSIGNMENTS,read


@pytest.mark.parametrize("filename",sorted(ASSIGNMENTS))
def test_defer_split_metadata(monkeypatch,filename,tmp_path):
    p = tmp_path / filename
    monkeypatch.setattr(seal,"LOCK",tmp_path/"absent.sha256")
    with pytest.raises(ValueError,match="verified source inventory"):
        read(p)


def test_partial_split_inventory(monkeypatch,tmp_path):
    lock = tmp_path/"partial.sha256"
    lock.write_text("# (c) 2026 Vlad-Andrei Pomirleanu\n")
    monkeypatch.setattr(seal,"LOCK",lock)
    def invalid():
        raise ValueError("Invalid source inventory")
    monkeypatch.setattr(seal,"verify",invalid)
    with pytest.raises(ValueError,match="Invalid source inventory"):
        read(tmp_path/"scratch.json")


@pytest.mark.parametrize("shape",[(32768,32768),(4,32768,32768),(65536,32768,3)])
def test_intermediate_shape(device,shape):
    from allocation_audit import Shapes
    audit = Shapes(device,32768)
    audit.observe("theta.sparse_origami","collapse.diff",(4,32768,16,3))
    with pytest.raises(ArithmeticError,match="Two order dimensions"):
        audit.observe("theta.sparse_origami","collapse.diff",shape)
    with pytest.raises(ArithmeticError,match="Incomplete"):
        audit.result()


@pytest.mark.parametrize("order",[4097,4103])
def test_short_final_leaf(device,order):
    """Cover both a singleton and an incomplete vector block."""
    from certify_v2 import chain
    result = chain(device,order,seed=1)
    assert [row["tile_rows"] for row in result["rows"]]==[64,2048,4096]
    for row in result["rows"]:
        assert not any(row["bits"].values())
        assert len(row["relative"])==38
        assert max(row["relative"].values())<1.e-6

