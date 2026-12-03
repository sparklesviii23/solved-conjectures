from pathlib import Path
import gzip,json,os
from concurrent.futures import ProcessPoolExecutor
from fit import fit,geometry
from verify import verts,center_mixtures,effects,suitable,BC
root=Path(__file__).resolve().parent
def run_one(args):
    k,shape,Ms=args
    E=effects(shape)
    misses=[j for j in range(144) if not suitable(E[j],Ms[j],shape,BC)]
    if not misses:return {}
    records=fit(geometry(shape)[misses])
    return {f'{k},{j}':r for j,r in zip(misses,records)}
if __name__=='__main__':
    Ms=center_mixtures();out={}
    with ProcessPoolExecutor(max_workers=min(6,os.cpu_count() or 1)) as workers:
        for records in workers.map(run_one,[(k,s,Ms) for k,s in enumerate(verts())]):out.update(records)
    (root/'corners.json.gz').write_bytes(gzip.compress(json.dumps(out,separators=(',',':')).encode(),mtime=0))
    print('CORNER_FITS',len(out),flush=True)
