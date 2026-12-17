"""© 2026 Vlad-Andrei Pomirleanu. Prepare frozen 10ZT input and pair record."""
import json
from pathlib import Path
from src.nucleo_planar_wrapper import predict, geometry

source = Path('../nucleo-crack/external/verified_inputs/mol9.json')
raw = source.read_bytes()
seq = json.loads(raw)[0]['sequences'][0]['rnaSequence']['sequence']
assert len(seq) == 100
record = predict(seq)
rows = []
for size in (32,64):
    for order in ('dual_tree','2d_spectral','1d_seq','random'):
        layout, plan = geometry(record, order, size)
        rows.append(dict(b=size, order=order, far=plan.far.tolist(), perm=layout.perm.tolist()))
Path('results/10ZT.json').write_bytes(raw)
Path('results/pairs.json').write_text(json.dumps(record))
Path('results/layouts.json').write_text(json.dumps(rows,indent=2))
