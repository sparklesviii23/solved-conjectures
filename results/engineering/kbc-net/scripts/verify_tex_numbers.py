"""Reconstruct the numerical leaves of the monograph. Vlad-Andrei Pomirleanu."""
from pathlib import Path
import json, re, sys, statistics, math, hashlib
from decimal import Decimal
root=Path(__file__).resolve().parents[1]
paper=root/'paper'
res=root/'results'
write=sys.argv[1:]==['--write']
assert __debug__
def check(path,s):
    if write: path.write_text(s)
    if path.read_text()!=s: raise ValueError(path)
def read(k): return json.loads((res/(k+'.json')).read_text())
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def close(a,b):assert math.isclose(a,b,abs_tol=1e-10), (a,b)
def fmt(x):
    if x is None:return '--'
    if isinstance(x,str):return x
    if isinstance(x,int):return f'{x:,}'
    return f'{x:.5g}'
def table(name,head,rows):
    lines=[r'\begingroup\small\setlength{\tabcolsep}{4pt}',r'\begin{longtable}{l'+'r'*(len(head)-1)+'}',r'\toprule '+' & '.join(head)+r'\\ \midrule\endhead']
    for row in rows:
        assert len(row)==len(head)
        lines.append(' & '.join(map(fmt,row))+r'\\')
    lines+= [r'\bottomrule\end{longtable}\endgroup']
    check(paper/(name+'.tex'),'\n'.join(lines)+'\n')
b=read('benchmarks')
d=read('design')
s=read('scaling')
a=read('kbc_ab')
pub=read('public')['splits']
sp=read('split_check')
bill=read('modal_ledger')
assert sum(Decimal(i['billed_usd']) for i in bill['jobs'])==Decimal(str(bill['total_usd']))
assert not any(i['containers_after'] for i in bill['jobs']) and not bill['running_containers']
pair,=[i for i in s['comparisons'] if 'paired' in i]
dense,kbc=pair['paired']
close(dense['ms']/kbc['ms'],pair['speedup'])
close(100*(1-kbc['peak_bytes']/dense['peak_bytes']),pair['saved_pct'])
end=s['rows']['A100/KBC-Net/FP32'][-1]
def mean(k,t,m='KBC-Net'):return b[k][m][t]['mean']
def ratio(k):return mean(k,'overlap','Dense')/mean(k,'overlap')
vals=dict(speed=f"{pair['speedup']:.2f}",saving=f"{pair['saved_pct']:.2f}",paired=pair['N'],
          largest=end['N'],gb=f"{end['peak_bytes']/1e9:.2f}",mratio=f"{ratio('M4_A'):,.0f}",lratio=f"{ratio('L4_A'):,.0f}",
          ma=f"{mean('M4_A','agreement'):.4f}",la=f"{mean('L4_A','agreement'):.4f}",
          md=f"{mean('M4_D','dist'):.4f}",ld=f"{mean('L4_D','dist'):.4f}",
          ref=f"{d['thresholds']['floors']['smacof_dist']:.4f}",floor=d['thresholds']['floors']['rigorous_sq_floor'],
          rna=f"{mean('L4_R1','agreement'):.4f}",bond=f"{mean('L4_R2','bond'):.4f}",
          hits=int(mean('L4_R1','contacts')*sp['eligible_pairs']),eligible=sp['eligible_pairs'],
          identity=f"{100*read('public')['identity_max']:.3f}",mol=sum(pub['R2']['counts'].values()),
          structures=sp['structures'],usd=str(bill['total_usd']),jobs=len(bill['jobs']),live=bill['running_containers'],
          seeds=len(d['seeds']),budget=d['budgets']['A'],short=d['budgets']['R1'],dbudget=d['budgets']['D'],fit=d['fit_min'])
for key,v in b.items():
    label=key.replace('_','')
    ms={'A':'rmsd agreement contacts overlap','D':'dist sq','R1':'rmsd agreement tm contacts overlap','R2':'rmsd mae bond overlap'}[key.split('_')[1]].split()
    rows=[]
    for m,t in v.items():
        for metric,z in t.items():
            if isinstance(z,dict) and 'values' in z and 'mean' in z:
                close(statistics.mean(z['values']),z['mean'])
                if len(z['values'])>1:close(statistics.stdev(z['values']),z['sd'])
        rows.append([m,len(t['seeds']),t['params']]+[t[x]['mean'] for x in ms]+[t['peak_mib']['mean']])
    table(label,['Model','Runs','Weights']+[i.replace('agreement','Agr.').replace('contacts','Rec.') for i in ms]+['MiB'],rows)
    table(label+'sd',['Model','Steps','Time (s)']+[i.replace('agreement','Agr.').replace('contacts','Rec.') for i in ms]+['ms'],[[m,t['steps']['mean'],t['seconds']['mean']]+[t[x]['sd'] if len(t['seeds'])>1 else None for x in ms]+[t.get('latency_ms',{}).get('mean')] for m,t in v.items()])
table('variants',['Variant','RMSD','Agr.','Rec.',r'Overlap (\%)','Steps'],[[k.split('/')[0],t['test']['all']['rmsd'],t['test']['all']['agreement'],t['test']['all']['contacts'],100*t['test']['all']['overlap'],t['train']['steps']] for k,t in a.items() if k.endswith('seed0')])
table('splits',['Set','Partition','Count','Min size','Max size'],[[k,u,v['counts'][u],*v['sizes'][u]] for k,v in pub.items() for u in ['train','val','test']])
table('matched',['Model','Prep ms','Forward ms','GB','Step'],[[i['model'],i['prep_ms'],i['ms'],i['peak_bytes']/1e9,i['status']] for i in pair['paired']])
rows=[]
fits=[]
for key,group in s['rows'].items():
    tag=key.replace(' mixed','').replace('Pairmixer','PM').replace('KBC-Net','KBC')
    ex=[]
    for field in ['ms','prep_ms','peak_bytes']:
        f=s['fits'][key][field]
        if f['exponent'] is not None:
            pts=[(math.log(i['N']),math.log(i[field])) for i in group if i['N'] in f['sizes']]
            close(statistics.linear_regression(*zip(*pts)).slope,f['exponent'])
        ex.append(f['exponent'])
    fits.append([tag,*ex])
    for i in group:
        rows.append([tag,i['N'],i.get('prep_ms'),i.get('ms'),i.get('peak_bytes',0)/1e9 or None,i.get('step_ms'),i.get('step_peak_bytes',0)/1e9 or None,i.get('stage','--'),i['status'].replace('_',r'\_')])
table('fits',['Series',r'$\alpha_f$',r'$\alpha_p$',r'$\beta$'],fits)
table('grid',['Series','Size','Prep','Fwd','GB','Step','GB','Stage','Status'],rows)
inv=read('kbc_invariants')
cuda=read('invariants_cuda')
ts=read('test_summary')
assert len(inv)==len(cuda)==ts['total']==ts['passed']
vals.update(count=len(inv),initial=ts['initial_passed'])
samples=inv['3_sample_modes']
vals.update(modes=samples['r_s'],snr=f"{samples['kept']*100:.0f}",ms=f"{samples['ms_at_N_max']:.2f}",size=samples['N'],precision=a['KBC-Full/seed0']['condensate']['precision'])
def metrics(v):
    x,y,z,w,g,h,c=list(v.values())[:7]
    assert all(l>r for l,r in zip(g['stress'],g['stress'][1:]))
    return [x['worst'],y['max_abs_error'],z['kept'],z['ms_at_N_max'],w['operator_rel_error'],w['worst_rmsd'],g['equivariance'],g['sigma6_over_sigma1'],g['triangle_violations'],g['triples'],h.get('host_transfers',h.get('counts',{}).get('default',{}).get('host')),c['rel_difference']]+[str(i['bad'])+'/'+str(i['tensors']) for i in list(v.values())[7:]]
table('checks',['Diagnostic','MLX','CUDA'],list(zip(['I1 worst','I2 maximum','I3 ratio','I3 ms','I4 operator','I4 RMSD','I5 motion','I5 spectral ratio','I5 violations','I5 triples','I6 host','I6 chunk']+[k.replace('7_gradients/','I7 ') for k in list(inv)[7:]],metrics(inv),metrics(cuda))))
limit=read('protocol')['threshold']
ac=d['acceptance']
vals.update(limit=limit,pairgate=ac['pair'],forwardgate=ac['forward'])
cross=[]
repeats=[]
control=[]
for n,t in read('parity_cuda').items():
    out=t['outputs']
    grads=t['gradients'].values()
    assert max(out['dP'],out['dE'])<ac['pair'] and max(out.values())<ac['forward'] and max(grads)>limit
    cross.append([n,*[out[i] for i in ['X','dP','dE','distances']],max(grads),sum(x>=limit for x in grads),len(grads)])
    for name,r in read('sensitivity')[n].items():
        if name.startswith('repeat'):
            w=r['witness']
            bound=abs(w['left']-w['right'])/w['norm_sum']
            close(bound,w['minimum_common_error'])
            repeats.append([n,name.replace('_',' '),r['X'],r['gradient'],bound])
    u=read('solver_control')[n]
    control.append([n,u['dP'],u['dE'],u['pivot_inverse'],u['stages'][0],u['X']])
table('cross',['Size','Position','Pivot','Edge','Distances','Max grad.','Fail','Total'],cross)
table('repeat',['Size','Series','Position','Max grad.','Bound'],repeats)
table('control',['Size','Pivot','Edge','Inverse','Start','Position'],control)
vals.update(low=f"{min(x[3] for x in repeats):.4f}",high=f"{max(x[3] for x in repeats):.4f}")
bm=read('bmh_invariants')['3b_contact_snr']['mean']
vals.update(raw=f"{bm['seg_snr_raw']:.2f}",wood=f"{bm['seg_snr_bose_woodbury']:.2f}",false=f"{100*(1-bm['prec_bmh']):.1f}",gmt=read('bench_ab')['GMT-Full']['test']['all']['contacts'],bmh=mean('M4_A','contacts','BMH-Net'))
gates={}
for tag,title in [('G','GMT_V1'),('B','BMH'),('K','KBC')]:
    record=[]
    for line in (root/f'RESULTS_{title}.md').read_text().splitlines():
        if line.startswith('|') and re.search(r'\*\*(PASS|FAIL)\*\*',line):
            i,desc,*_,status=map(str.strip,line.strip('|').split('|'))
            record.append([i,'Light-cone identity' if desc.startswith('Light-cone') else desc,status.strip('*')])
    gates[tag]=record
    vals[tag+'pass']=sum(i[-1]=='PASS' for i in record)
    vals[tag+'total']=len(record)
check(res/'gates.json',json.dumps(gates,indent=1)+'\n')
check(paper/'values.tex',''.join(r'\expandafter\def\csname kbc'+k+r'\endcsname{'+fmt(v)+'}\n' for k,v in vals.items()))
from ledger_tex import render
check(paper/'claims.tex',render(gates))
for line in (res/'kbc_code_lock/sha256_before_runs.txt').read_text().splitlines():
    h,p=line.split(maxsplit=1)
    assert digest(root/p)==h,p
for name in ['main','study','theory','ledger']:
    src=(paper/(name+'.tex')).read_text()
    assert not re.search(r'(?<![A-Za-z])\d+\.\d+',re.sub(r'(?s)\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}','',src.split('\\begin{document}')[-1])),name
    for key in re.findall(r'\\vnum\{(\w+)\}',src): assert key in vals,key
# Recompute the aggregates in a separate directory. Keep the archived files intact.
import tempfile, subprocess, shutil, os
for task,key in [('R1','pdb_rna'),('R2','mol3d')]:
    assert digest(root/'data'/(key+'_splits.json'))==pub[task]['sha256']
with tempfile.TemporaryDirectory() as work:
    dst=Path(work)/'results'
    shutil.copytree(res,dst)
    for k in ['benchmarks','scaling','frozen']:
        (dst/(k+'.json')).unlink()
    subprocess.run([sys.executable,str(root/'scripts/aggregate.py')],cwd=work,
                   env=dict(os.environ,R=str(root)),check=True)
    for k in ['benchmarks','scaling','frozen']:
        assert json.loads((dst/(k+'.json')).read_text())==read(k),k
print('All generated tables, values, aggregates, split digests and locked source hashes match.')
