# (c) 2026 Vlad-Andrei Pomirleanu
"""Interior, nested and disjoint complete antiparallel stems."""

import pytest
from interior_ladders import PLANTS,run


@pytest.mark.parametrize("n,pairs",PLANTS)
def test_interior_ladders(n,pairs):
    z=run(n,pairs,2,repeats=1)
    assert z["genus"]==0 and not any(z["changed_bytes"].values())
    assert z["recovered"]==[r for i,j,r in pairs]
    assert z["span"]==max(j-i for i,j,r in pairs)
    if n==32867:
        assert z["span"]==32768

