"""Re-evaluate saved scores, checking the numerical spectral floors."""
from floor import *
def audit(tag):
    model=np.load(tag+'.npz')
    n,d,h,f,a,nu,delta=model['opts']
    opts=(int(n),int(d),int(h),int(f),int(a),nu,delta)
    w=model['z']
    r,c,j=model['rows'],model['cost'],model['idx']
    nrows=len(r)
    calc=packed0(r[j],c,opts)[0]@w
    gm=float(model['gap'])
    assert abs(gm-min(calc))<2.e-6
    note='finite gap collapsed'if gm<=1.e-7 else 'training only'
    path=Path(tag+'-fresh.npz')
    if path.exists():
        t=np.load(path)
        X=t['cost'];R=t['rows']
        assert not set(map(tuple,R)).intersection(map(tuple,r))
        v=packed0(R,X,opts)[0]@w
        assert np.max(abs(v-t['vals']))<1.e-7
        mat=np.einsum("nik,krs->nirs",X.reshape(-1,3,4),P)
        rel=np.linalg.eigvalsh(mat)[:,:,0]/tr(mat)
        assert np.max(abs(tr(mat).sum(1)-1))<2.e-6 and rel.min()>delta-1.e-4
        note=f'fresh {sum(v< -1.e-7)}/{len(v)} min {v.min():.9g} share {rel.min():.9g}'
    print(tag,'N',int(n),'d',delta,'nu',nu,'rows',nrows,'gap',f'{gm:.9g}',note,flush=True)
if __name__=="__main__":
    for p in sorted(Path('.').glob('*.npz')):
        if not p.stem.endswith('-fresh')and (p.stem[0]!='h' or 'hard' in sys.argv):audit(p.stem)
