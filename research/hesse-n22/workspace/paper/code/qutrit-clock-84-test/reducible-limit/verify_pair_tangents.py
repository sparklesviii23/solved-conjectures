"""Replay the two-pair-center and finite-split certificates using exact arithmetic."""
import gzip
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent / name) for name in ('cert', 'search')]
from verify_primal import verify_data
from verify_sub_hesse import verify_witness


def read_fixture(name):
    return json.loads(gzip.decompress((here / name).read_bytes()))


center, = read_fixture('two-pair-center-primal.json.gz')
for i, j in ((2, 8), (6, 7)):
    assert center['rays'][i] == center['rays'][j]
    assert all(not {i, j} <= set(row['triple']) for row in center['clocks'])
verify_data(center)

finite, = read_fixture('tangent-primal.json.gz')
dual = read_fixture('tangent-dual.json.gz')
for key in ('rays', 'rays_denom', 'center_radius'):
    assert finite[key] == dual[key]
verify_data(finite)
verify_witness(dual)
