import gzip,json
from collections import Counter
from pathlib import Path
import numpy as np
from transport import proposed,here

def run():
    rec=[]
    for kind in ('scout','descent'):
        with gzip.open(here.parent/'search'/f'{kind}.jsonl.gz','rt') as lines:
            for line in lines:
                item=json.loads(line)
                z=np.array(item['rays']);R=z[...,0]+1j*z[...,1]
                choices=[(.15,1)]
                first=proposed(R,*choices[0])
                scores=[first]
                if first<=0:
                    choices.extend([(.20,1),(.12,.85),(.155,.9),(.22,1.10),(.10,1.2),(.18,.75)])
                    scores.extend(proposed(R,*opt) for opt in choices[1:])
                rec.append(dict(kind=kind,name=item['name'],family=item['family'],scores=scores,choices=choices))
    (here/'scout-metric.json.gz').write_bytes(gzip.compress(json.dumps(rec,separators=(',',':')).encode(),mtime=0))
    fail=[r for r in rec if max(r['scores'])<=0]
    print(len(rec),sum(r['scores'][0]<=0 for r in rec),len(fail),Counter(r['family'] for r in fail))
    print(sorted([(max(r['scores']),r['name']) for r in rec])[:8])
if __name__=='__main__':run()
