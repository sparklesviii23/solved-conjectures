from phases import *
from pathlib import Path
from collections import Counter
if __name__=="__main__":
    for f in sorted(Path('.').glob('*.npz')):
        d=np.load(f)
        r,u,e=d['r'],d['u'],float(d['e'])
        np.testing.assert_allclose(r.T@(u[:,None]*r.conj()),I,atol=2.e-10)
        p=probs(r,u,e)
        V,A,x,m=stress(r,u,p)
        np.testing.assert_allclose(m,d['m'],atol=1.e-9)
        assert abs(V-float(d['v']))<1.e-6
        W=d['A']
        assert np.min(np.linalg.eigvalsh(W))>-1.e-6
        assert np.linalg.norm(np.einsum('tij,tj->ti',W,r))<1.e-8
        assert abs(m@np.trace(W,axis1=-1,axis2=-2)-1)<1.e-7
        print(f.stem,'power',e,'raw',V,'fixed polar',fixed(r,u,e)[0])
    for n in range(6,10):
        lines=Path('s%d.log'%n).read_text().splitlines()[:-1]
        scores=[float(row.split()[2 if n==6 else 1]) for row in lines]
        assert min(scores)>.793128-1.e-7
        print('size',n,'saved scores',len(scores),'min',min(scores))
    for f in ['e1','e1.5','e2','e4','n7','n8','n9']:
        rows=Path(f+'.log').read_text().splitlines()
        assert rows[-1].startswith('best') and not any('skip' in k for k in rows)
        print(f,'runs',len(rows)-1)
