"""Malformation tests. Keep the originals fixed."""
from pathlib import Path
import tempfile,sys,gzip,json
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'qutrit-six-pure-extended'))
import replay
assert __debug__
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'altered.gz'
    for k in ('negative diagonal','invalid price','zero objective','wrong band','nonpositive harmonic'):
        with gzip.open('d1249.json.gz','rt') as f:data=json.load(f)
        if k=='negative diagonal':data[6][0][5][0]=-1
        if k=='invalid price':data[4][0]=-1
        if k=='zero objective':data[3][-1]=0
        if k=='wrong band':data[1]='1.54'
        if k=='nonpositive harmonic':data[-2][0][0]=-1
        path.write_bytes(gzip.compress(json.dumps(data).encode(),compresslevel=1))
        try:replay.check(path)
        except AssertionError:print('Rejected',k,flush=True)
        else:raise ArithmeticError(k)
