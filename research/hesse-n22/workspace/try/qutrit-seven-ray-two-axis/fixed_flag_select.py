"""Select triples for independent exact verification of the quantitative near-flag test."""
from pathlib import Path
import itertools,sys,json
import numpy as np
root=Path(__file__).resolve().parent
def run():
    data=json.loads((root/'fixed_records.json').read_text());o=[]
    for row in data:
        if '-core' in row['name']:continue
        r=np.array(row['r'][0])+1j*np.array(row['r'][1]);r=r/np.linalg.norm(r,axis=1)[:,None]
        found=[]
        for f in range(7):
            for i,j in itertools.combinations([t for t in range(7) if t!=f],2):
                A=r[[i,j]];ax=A@r[f].conj()
                if max(abs(ax))>=1/60-1e-12:continue
                q=A-ax[:,None]*r[f];q=q/np.linalg.norm(q,axis=1)[:,None];c=abs(q[0]@q[1].conj())**2
                if c<1/3-1e-12:found.append((c,(f,i,j)))
        if found:o.append(dict(name=row['name'],r=row['r'],labels=min(found)[1]))
    (root/'fixed_flag_cases.json').write_text(json.dumps(o,separators=(',',':')))
    print('near-flag hits',len(o))
if __name__=='__main__':run()
