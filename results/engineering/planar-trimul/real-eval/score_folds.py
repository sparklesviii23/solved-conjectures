"""© 2026 Vlad-Andrei Pomirleanu. Native and paired evaluation."""
import sys,os,json,tempfile
from pathlib import Path
import numpy as np
from src.health import coords, health
from scipy.spatial.distance import pdist

ext=Path('../nucleo-crack/external').resolve()
work=Path('results/tmp').resolve()
work.mkdir(exist_ok=True)
os.environ.update(NUCLEO_USALIGN=str(ext/'USalign'),NUCLEO_OST=str(ext/'ost/bin/ost'),TMPDIR=str(work))
tempfile.tempdir=str(work)
sys.path.insert(0,str(ext/'src/benchmark'))
from scoring.score import score_pair,score_tm,_kabsch_rmsd
from scoring import prep,align
from scoring.tools import assert_environment

panel=json.load(open('results/panel.json'))
def native(tag):
    if tag=='9YN7':
        return ext/'new_reference/9yn7.cif'
    return next(f for f in (ext/'testsrc/benchmark/data').rglob('*')
                if f.stem.lower()==panel[tag]['tag'] and f.suffix in ('.pdb','.cif'))


def helix_error(tag,mdl,ref):
    corr=align.correspond(mdl,ref)
    native_map={(c.cid,r.seqid.num):r for c in ref.chains for r in c.residues}
    lookup={r.seqid.num:native_map[p.ref_cid,n] for p in corr.pairings for n,r in p.pairs}
    pairs=set(map(tuple,panel[tag]['pairs']))
    groups=[]
    for i,j in sorted(pairs):
        if (i-1,j+1) in pairs:
            continue
        stem=[]
        while (i,j) in pairs:
            stem.extend([i,j])
            i+=1
            j-=1
        if len(stem)>=4:
            groups.append(stem)
    points=[]
    for stem in groups:
        xyz=[]
        for i in stem:
            m=mdl.chains[0].residues[i]
            n=lookup.get(m.seqid.num)
            if n is not None and n.find_atom("C1'",'*'):
                xyz.append([coords(r.find_atom("C1'",'*')) for r in (m,n)])
        if len(xyz)>=4:
            points.append(np.mean(xyz,0))
    if len(points)<2:
        return None
    a,b=np.stack(points,axis=1)
    return float(np.mean(abs(pdist(a)-pdist(b))))


def measure(tag,f,stock):
    ref=native(tag)
    rec=score_pair(f,ref)
    mdl=prep.load(f,is_reference=False)
    base=prep.load(stock,is_reference=False)
    def c1(s):
        return np.array([coords(r.find_atom("C1'",'*')) for r in s.chains[0].residues])
    assert len(c1(mdl))==len(panel[tag]['sequence'])
    vals=dict(tm=rec.tm.value,lddt=rec.lddt_ost.value,rmsd=rec.rmsd_c1p_kabsch.value,
              stock_tm=score_tm(f,stock).value,stock_rmsd=float(_kabsch_rmsd(c1(mdl),c1(base))),
              helix=helix_error(tag,mdl,prep.load(ref,is_reference=True)),**health(mdl.chains[0].residues))
    if any(v is None for k,v in vals.items() if k!='helix'):
        print(f,rec.tm,rec.lddt_ost,rec.rmsd_c1p_kabsch,flush=True)
    return vals


if __name__=='__main__':
    print(assert_environment(),flush=True)
    output=Path('results/fold_scores.json')
    results=json.loads(output.read_text()) if output.exists() else {}
    for folder in map(Path,sys.argv[1:]):
        for file in sorted(folder.glob('*.cif')):
            tag,arm=file.stem.split('_',1)
            arm,draw=arm.rsplit('_',1)
            if file.stem in results:
                continue
            vals=measure(tag,file,folder/f'{tag}_stock_dense_{draw}.cif')
            results[file.stem]=dict(target=tag,arm=arm,draw=int(draw),**vals)
            output.write_text(json.dumps(results,indent=2))
            if draw=='4':
                print(tag,arm,len(results),flush=True)
