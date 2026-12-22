#!/usr/bin/env -S python3 -SB
# (c) 2026 Vlad-Andrei Pomirleanu
"""Tables of registered measurements for the results report. No fitting or scoring."""
import sys
import os
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import bootstrap
if __name__=='__main__':bootstrap.enter()
from statistics import mean,stdev
from seal import ROOT,read,sha,ensure,CREDIT,require_test,QUAL
from schur.models import *
from schur.datasets import ORDERS
from summary import TOTAL
from evaluate import location
from systems import path_for
from fitting import SEEDS

DISPLAY=(*BASE,S16,S32)
DASH='—'
def fmt(x,d=3):
    return DASH if x is None else f'{x:,.{d}f}'
def tup(x):
    return DASH if x is None else fmt(x,3 if x<1 else 2 if x<10 else 1)
def ms(x):
    return DASH if x is None else fmt(x,2 if x<20 else 1 if x<500 else 0)
def unit(x,scale=1.e6):return DASH if x is None else fmt(x/scale,1)
def table(header,rows):
    def line(row):return '| '+' | '.join(str(u) for u in row)+' |'
    out=[line(header),line(['---']+['---:']*(len(header)-1))]
    for row in rows:
        ensure(len(row)==len(header),'Column count')
        out.append(line(row))
    return '\n'.join(out)
def fmt_seed(row):
    return f"{fmt(mean(row),4)} ± {fmt(stdev(row),4)}"
def ratio(x,y):return 100*(x/y-1.)
class Report:
    def __init__(self):
        d=read(TOTAL)
        ensure(d['lock']==require_test(),'Summary binding')
        self.d=d;self.cost={}
        for r in d['systems']:
            self.cost[r['name'],r['dtype'],r['n']]=r
        self.rows=d['scores']
        self.by_case={}
        for task,key,n in sorted({(x['task'],x['source'],x['n']) for x in self.rows}):
            self.by_case[task,key,n]=read(location(task,key,'all' if key=='R2' else n))['rows']
    def r(self,name,n,dt='fp32'):
        return self.cost.get((name,dt,n),{})
    def value(self,task,name,n,key,source=None):
        rows=[t for t in self.rows if t['task']==task and t['name']==name and (source is None or t['source']==source)
              and (t['n']==n if isinstance(n,int) else t['n'] in n)]
        if not rows:return None
        values=[r['scores'].get(key,r.get(key)) for r in rows]
        if None in values:return None
        return (max if key in ('step_active','active') else mean)(values)
    def seeds(self,task,name,n,metric,source=None):
        vals=[]
        for seed in SEEDS:
            rows=[r['scores'][metric] for (t,k,u),cases in self.by_case.items() if t==task and
                  (u==n if isinstance(n,int) else u in n) and (not source or source==k)
                  for r in cases if r['name']==name and r['seed']==seed]
            if not rows:return DASH
            vals.append(mean(rows))
        return fmt_seed(vals)
    def rows1(self,n,names):
        for m in names:
            op=lambda k:self.value('N1',m,n,k)
            yield [m,fmt(op('nll'),5),self.seeds('N1',m,n,'auprc'),fmt(op('top_l'),5),fmt(op('top_fifth'),5),
                   fmt(op('violation_rate'),8),ms(op('forward_ms')),ms(op('step_ms')),unit(op('step_active'))]
    def rows2(self,n,names):
        for m in names:
            op=lambda k:self.value('N2',m,n,k)
            yield [m,self.seeds('N2',m,n,'potential'),fmt(op('force_mae'),6),fmt(op('force_cosine'),5),
                   fmt(op('residual'),5),ms(op('forward_ms')),unit(op('active')),ms(op('step_ms')),unit(op('step_active'))]
    def tables_n1(self):
        names=[m for m in PRIMARY if m not in (DENSE,MIX)]
        keys=['Model','NLL, nats','AUPRC ± SD','P at L','P at L/5','Violation rate','All pairs, ms','Step, ms','Step, MB']
        yield '### N1 at shared orders'
        yield 'The first table gives each of ten structure and order combinations equal weight. Each order from 128 to 2,048 occurs in both assemblies. The forward column covers all unordered queries. The step uses a maximum of 4,096 sampled queries. Ranking and the triangle check are separate scoring operations.'
        yield table(keys,self.rows1((128,256,512,1024,2048),PRIMARY))
        yield '### N1 by order'
        yield 'Each entry gives distogram NLL in nats followed by long-range average precision. The last column contains the complete 7K00 assembly.'
        def pair(m,n):
            x=self.value('N1',m,n,'nll');p=self.value('N1',m,n,'auprc')
            return DASH if x is None else fmt(x,4)+' / '+fmt(p,5)
        orders=(128,256,512,1024,2048,10133)
        yield table(['Model',*[f'{n:,}' for n in orders]],[[m,*[pair(m,n) for n in orders]] for m in PRIMARY])
        yield '### Full N1 assembly'
        yield table(keys,self.rows1(10133,names))
        stats=[]
        for (t,k,n),data in self.by_case.items():
            if t!='N1':continue
            s=data[0]['scores']
            stats.append([k,f'{n:,}',f"{s['eligible']:,}",f"{s['contacts']:,}",fmt(s['contacts']/s['eligible'],6),f"{s['triples']:,}"])
        yield 'The positive fraction is the contact prevalence among eligible pairs. The triple count covers distinct unordered sites.'
        yield table(['Source','Sites','Eligible pairs','Contacts','Positive fraction','Triples'],stats)
    def tables_n2(self):
        keys=['Model','Potential ± SD','Force MAE','Cosine','Work residual','Fwd, ms','Fwd, MB','Step, ms','Step, MB']
        yield '### N2 at shared orders'
        yield 'These means give equal weight to all six cases at 512 and 2,048 sites. Smaller values are better for errors and the work residual. Larger values are better for force cosine.'
        yield table(keys,self.rows2((512,2048),PRIMARY))
        yield '### N2 by order'
        yield 'Each entry gives relative potential error and force component MAE. The first five orders average 7K00, 4V88 and disordered silicon. The last order uses 7K00 alone.'
        def pair(m,n):
            x=self.value('N2',m,n,'potential');p=self.value('N2',m,n,'force_mae')
            return DASH if x is None else fmt(x,4)+' / '+fmt(p,5)
        orders=(512,2048,8192,32768,65536,142090)
        yield table(['Model',*[f'{n:,}' for n in orders]],[[m,*[pair(m,n) for n in orders]] for m in PRIMARY])
        for n in (65536,142090):
            yield f'### N2 at {n:,} sites'
            yield table(keys,self.rows2(n,[m for m in PRIMARY if m not in (DENSE,MIX)]))
        yield '### Field maps'
        yield 'The maps use one raw state per model, seed 13. The values in the following table use all three seeds. The map legend gives the mean length of a vector error. Force MAE here is a component-wise quantity.'
        yield table(['Source','Model','Sites','Relative potential','Force MAE','Force cosine','Work residual'],
                    [[key,m,f'{n:,}',*[fmt(self.value('N2',m,n,k,key),6) for k in ('potential','force_mae','force_cosine','residual')]]
                       for key,n in (('7K00',142090),('aSi',65536)) for m in (S16,FNO,VECTOR,ATTN)])
    def tables_n3(self):
        yield '### N3a displacement'
        yield 'All entries are direct three-vector RMSD in Å. The first column pools 8,880 sites from 500 molecules. Silicon columns each refer to a single noisy crop. The last row gives the error without a displacement.'
        orders=(500,512,2048,8192,32768,65536)
        rows=[[m if m else 'Zero displacement',*[fmt(self.value('N3a',m or S16,n,'rmsd' if m else 'uncorrected'),5) for n in orders]]
              for m in (*PRIMARY,None)]
        yield table(['Model','All QM9',*[f'{v:,} Si' for v in orders[1:]]],rows)
        yield '### N3b approximation to the frozen teacher'
        yield 'Each relative error uses all 64 channels of every unordered pair. The two test structures receive equal weight. The last two columns give the time for one update on 4,096 sampled queries.'
        def row(m):
            return [m,self.seeds('N3b',m,512,'relative'),self.seeds('N3b',m,2048,'relative'),
                    *[fmt(self.value('N3b',m,n,'rmse'),6) for n in (512,2048)],
                    *[ms(self.value('N3b',m,n,'step_ms')) for n in (512,2048)]]
        order=('SchurOp-8','Random-8',S16,'Random-16',S32,'Random-32','Global-16',STANDARD,FAST,LOW,MIX,ATTN)
        yield table(['Student','Relative at 512','Relative at 2,048','RMSE at 512','RMSE at 2,048','ms at 512','ms at 2,048'],map(row,order))
        yield '### Sensitivity to vertex order'
        yield 'The percentage change is 100 times the Morton error divided by the random-order error, minus 100. A negative value favors Morton order. The order comparison is paired by seed and test structure.'
        rows=[]
        for rank in (8,16,32):
            for n in (512,2048):
                m=self.value('N3b',f'SchurOp-{rank}',n,'relative');r=self.value('N3b',f'Random-{rank}',n,'relative')
                rows.append([rank,f'{n:,}',fmt(m,6),fmt(r,6),f'{ratio(m,r):+.3f}%'])
        yield table(['Budget','Sites','Morton','Random','Change'],rows)

    def tables_n4(self):
        yield '### N4 prepared scaling'
        yield 'Times are milliseconds for one N2 update. The five competing trunks use compiled FP32 here. Both SchurOp variants use the two-slice path. Rows with a dash are outside the registered allocation limit. At 1,048,576 sites the geometry switches to a scan.'
        yield table(['Sites',*DISPLAY],[[f'{n:,}',*[ms(self.r(m,n).get('step_ms')) for m in DISPLAY]] for n in ORDERS])
        yield '### N4 forward time and active update memory'
        yield 'Each entry gives forward time in ms and peak active update memory in MB. A forward pass may fit even if the update does not.'
        def pair(m,n):
            v=self.r(m,n)
            return (ms(v['forward_ms'])+' / '+unit(v.get('step_active'))) if v.get('status')=='measured' else DASH
        yield table(['Sites',*DISPLAY],[[f'{n:,}',*[pair(m,n) for m in DISPLAY]] for n in ORDERS])
        yield '### N4 cost of the arithmetic'
        yield 'These four paths reuse the same selected SchurOp-16 coefficients for each seed. The latency factor divides the two-slice step time by each row’s step time. A factor above one means the row runs faster. The numerical columns give maximum relative differences in ppm from standard FP32 autograd on the same weights. Total memory is the combined charge.'
        rows=[]
        for n in (256,2048,8192,32768,262144,1048576):
            fixed=self.r(S16,n)
            for name,dt in ((S16,'fp32'),(FAST,'fp32'),(STANDARD,'fp32'),(LOW,'bf16')):
                r=self.r(name,n,dt)
                rows.append([name,f'{n:,}',ms(r['preparation_ms']),ms(r['forward_ms']),ms(r['step_ms']),
                             unit(r['step_active']),unit(r['step_combined']),fmt(fixed['step_ms']/r['step_ms'],3),
                             tup(r.get('output_ppm')),tup(r.get('gradient_ppm'))])
        yield table(['Mode','Sites','Prep, ms','Fwd, ms','Step, ms','Active, MB','Total, MB','Factor','Output','Gradient'],rows)
        yield '### N4 cross-backend numerical differences'
        yield 'The comparison uses the whole fitted readout at fixed coefficients. The gradient columns compare the coefficient gradient of the supervised loss. The projection columns compare the gradient of a fixed linear functional of the output. Each value is the maximum across the three seeds in ppm.'
        rows=[]
        for n in ORDERS[:5]:
            a=read(path_for(S16,'fp32',n))['rows']
            cells=[]
            for b in ('mlx','torch'):
                for k in ('loss_output','loss_gradient','directional'):
                    value=max(t['cpu'][b][k] if k!='directional' else t['cpu'][b][k]['gradient'] for t in a)
                    cells.append(fmt(value,4))
            rows.append([f'{n:,}',*cells])
        yield table(['Sites','MLX output','MLX gradient','MLX projection','PyTorch output','PyTorch gradient','PyTorch projection'],rows)
        yield '### N4 baseline arithmetic'
        yield 'Each entry gives forward and update time in milliseconds. The largest columns show the cost of the whole graph. A separate set of rows below records forward-only heap endpoints.'
        rows=[]
        for name in BASE:
            for n in ((512,2048,4096) if name in (DENSE,MIX) else (512,2048,65536,262144,1048576)):
                cells=[]
                for dt in ('fp32','fp16','bf16'):
                    t=self.r(name,n,dt)
                    if t.get('status')!='measured':cells.append(DASH);continue
                    cells.append(ms(t['forward_ms'])+' / '+ms(t.get('step_ms')))
                rows.append([name,f'{n:,}',*cells])
        yield table(['Baseline','Sites','FP32','FP16','BF16'],rows)
        rows=[]
        for t in self.d['systems']:
            if t['endpoint']:
                rows.append([t['name'],t['dtype'].upper(),f"{t['n']:,}",ms(t['forward_ms']),unit(t['active']),
                             unit(t['combined']),'yes' if t['finite'] else 'no'])
        yield table(['Baseline','Precision','Last sites','Forward, ms','Active, MB','Combined, MB','Finite'],rows)
        yield '### N4 largest graph'
        yield 'Costs include all three timed states. Preparation is a separate measurement, shared across those states. The sum of preparation and a prepared operation estimates the cost for a new geometry. All memory entries use MB. Finite status covers the prediction, loss and gradient.'
        rows=[]
        for r in self.d['systems']:
            if r['n']!=1048576 or r['status']!='measured':continue
            kind='two-slice' if r['name'] in (S16,S32) else 'one-slice' if r['name']==FAST else r['dtype'].upper()
            rows.append([r['name'],kind,ms(r['preparation_ms']),ms(r['forward_ms']),ms(r['step_ms']),
                         unit(r['active']),unit(r['combined']),unit(r['step_active']),unit(r['step_combined']),
                         'yes' if r['finite'] and r['finite_gradient'] else 'no'])
        yield table(['Model','Math','Prep, ms','Fwd, ms','Step, ms','Fwd active','Fwd total','Step active','Step total','Finite'],rows)
    def fit_details(self):
        yield '### Training and validation'
        yield 'The four entries for a model are its median selected update across the three seeds and the mean measured training time per seed in seconds. Training times sum the timed optimizer calls. Validation, reference generation and data loading are separate.'
        def cell(m,t):
            z=[a for a in self.d['fits'] if a['task']==t and a['model']==m]
            return f"{sorted(a['selected_step'] for a in z)[1]:,} / {mean(a['seconds'] for a in z):,.1f}" if z else DASH
        yield table(['Model','N1','N2','N3a','N3b'],[[m,*[cell(m,t) for t in ('N1','N2','N3a','N3b')]]
                    for m in dict.fromkeys((*PRIMARY,*STUDENTS))])
    def details(self):
        return '\n\n'.join(['## Numerical tables',
             'The following tables use arithmetic means of the seed results, with equal weights for the specified cases. SD is the sample standard deviation of the three seed means. It describes variation with initialization and sampling. The same structures recur at different orders. The counts do not measure independent biological samples.',
             'Memory columns give maxima in decimal MB. Times use synchronized operations on prepared inputs except where preparation is shown. Differences in the last displayed digit can arise from rounding.',
             *self.tables_n1(),*self.tables_n2(),*self.tables_n3(),*self.tables_n4(),*self.fit_details()])+'\n'
def main():
    report=Report()
    notes=ROOT/'RESULTS.md'
    if (ROOT/'RELEASE.sha256').exists():raise ValueError('Publication sealed')
    marker='## Numerical tables'
    top=notes.read_text().split(marker)[0].rstrip()
    ensure(CREDIT in top and 'Executive' in top,'Executive summary required')
    notes.write_text(top+'\n\n'+report.details())
if __name__=='__main__':main()
