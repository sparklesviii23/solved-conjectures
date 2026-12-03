"""Allocate unused row margins independently at the four corners of a grid cell."""
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from fractions import Fraction as F
import json,re,sys
from zipfile import ZipFile
from check_bands import ARCHIVE,HERE,METHODS,lift

def fit(arg):
    name,level,base=arg
    sys.path.insert(0,str(ARCHIVE))
    field=METHODS[name.split('/')[0]]
    with ZipFile(ARCHIVE) as z:
        d=lift(json.loads(z.read(name)),level)
        s=z.read(field+'.py').decode().split('    count=0\n')[0]
    key='(flag,ip,js)' if field=='verify_default' else '(ip,js)'
    s=re.sub(r'raise ArithmeticError\(f"row [^\n]+', 'bad.add('+key+')',s)
    env={'__name__':field};exec(compile(s,field,'exec'),env)
    good=d['values']
    nodes=[tuple(n) for n in d['nodes']]
    ids={n:i for i,n in enumerate(nodes)}
    def errors(offsets):
        d['values']=[[r[0]-t,*r[1:]] for r,t in zip(good,offsets)]
        env['bad']=set()
        env['verify'](d)
        return env['bad']
    assert not errors([base]*len(nodes))
    total=[base]*len(nodes)
    for a,b in product(range(2),repeat=2):
        candidates=[k for k,n in enumerate(nodes) if n[-2]%2==a and n[-1]%2==b]
        lo={k:0 for k in candidates}
        hi={k:d['scale']//100 for k in candidates}
        for _ in range(12):
            trial=[base]*len(nodes)
            mid={k:(lo[k]+hi[k]+1)//2 for k in candidates}
            for k,t in mid.items():trial[k]+=t
            failed=errors(trial)
            bad_corners=set()
            for cell in failed:
                i,j=cell[-2:]
                n=cell[:-2]+(i+(i%2!=a),j+(j%2!=b))
                bad_corners.add(ids[n])
            for k,val in mid.items():
                if k in bad_corners:hi[k]=val-1
                else:lo[k]=val
        for k,v in lo.items():
            total[k]+=v//4
    assert not errors(total)
    return name,total

if __name__=='__main__':
    settings=json.loads((HERE/'shifts.json').read_text())
    settings['node_shifts']={}
    names=list(settings['shifts'])
    with ProcessPoolExecutor(max_workers=5) as pool:
        settings['node_shifts'].update(dict(pool.map(fit,[(n,F(settings['target']),settings['shifts'][n]) for n in names])))
    (HERE/'node-shifts.json').write_text(json.dumps(settings,indent=2)+'\n')
