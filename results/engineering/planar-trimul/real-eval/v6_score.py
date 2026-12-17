"""© 2026 Vlad-Andrei Pomirleanu. Official paired scoring against the archived predictions."""
import json,sys
from pathlib import Path
from score_folds import measure,assert_environment
assert_environment()
path=Path('results/v6_scores.json')
old=Path(sys.argv[1])
scores=json.loads(path.read_text()) if path.exists() else {}
for folder in map(Path,sys.argv[2:]):
    for f in sorted(folder.glob('*.cif')):
        tag,name=f.stem.split('_',1)
        arm,draw=name.rsplit('_',1)
        if f.stem in scores:
            continue
        assert json.loads((folder/(tag+'.json')).read_text())[arm]['initial_noise']==json.loads((old/(tag+'.json')).read_text())['stock_dense']['initial_noise']
        values=measure(tag,f,old/f'{tag}_stock_dense_{draw}.cif')
        scores[f.stem]=dict(target=tag,arm=arm,draw=int(draw),**values)
        path.write_text(json.dumps(scores,indent=2))
        if draw=='4':
            print(tag,arm,len(scores),flush=True)
