"""Generate rational local POVMs for the power-one replay on the archived power-two frame."""
import gzip
import json
from pathlib import Path
import sys
import numpy as np

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1] / 'qutrit-partition-lemma/search'))
from partition_sdp import PartitionSDP

with gzip.open(here / 'd2.json.gz', 'rt') as fp:
    data = json.load(fp)
rows = np.array(data['rays'], dtype=float)
rays = (rows[..., 0] + 1j * rows[..., 1]) / float(data['rays_denom'])
rays /= np.linalg.norm(rays, axis=1)[:, None]
sol = PartitionSDP(tolerance=1e-9).solve(rays, details=True)
den = 10**12
def encode(q):
    coords = [q[0,0].real, q[1,1].real]
    for i,j in ((0,1),(0,2),(1,2)):
        coords.extend((q[i,j].real, q[i,j].imag))
    return [int(round(x*den)) for x in coords]
blocks = []
for effects, mass in zip(sol['effects'], sol['masses']):
    q = effects/mass if mass > 1e-8 else np.tile(np.eye(3)/3, (3,1,1))
    shrink = min(1, 1e-8 + max(0, -np.linalg.eigvalsh(q).min())*4)
    blocks.append([encode((1-shrink)*f + shrink*np.eye(3)/3) for f in q[:2]])
with gzip.open(here/'d2_blocks.json.gz', 'wt') as fp:
    json.dump(dict(den=den, h=round(sol['v']*den), blocks=blocks), fp)
print(sol['v'])
