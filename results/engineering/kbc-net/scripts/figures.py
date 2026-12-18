"""Vector and raster plots. Vlad-Andrei Pomirleanu."""
import json,math
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch,Rectangle
from matplotlib.ticker import FuncFormatter,FixedLocator,NullLocator,MaxNLocator
import numpy as np
get=lambda s:json.loads(Path('results/'+s+'.json').read_text())
D,B,S,P=[get(k) for k in ('design','benchmarks','scaling','public')]
K='KBC-Net'
colors={K:'#2E86FF','Dense':'#E83E8C','Pairmixer':'#FF6B2B','EGNN':'#00C49A','GMT-v1':'#F5A623','BMH-Net':'#8E95A0'}
models=['Dense','Pairmixer','EGNN','GMT-v1','BMH-Net',K]
main=['Dense','Pairmixer','EGNN',K]
plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'axes.axisbelow':True,'font.size':10})
def canvas(title,sub,foot,count=2,height=5.8,width=14):
 global fig
 fig=plt.figure(figsize=(width,height),facecolor=bg)
 fig.text(.049,.945,title,color=ink,weight='bold',size=15.5,va='top')
 fig.text(.049,.945-.36/height,sub,color=muted,size=10.5,va='top')
 fig.text(.049,.052,'Source   '+foot,color=muted,size=8.5,va='bottom')
def style(ax,label):
 ax.set_facecolor(bg)
 ax.set_title(label,loc='left',size=11.5,color=ink,pad=14,weight='bold')
 for s in ['left','right','top']:ax.spines[s].set_visible(False)
 ax.spines['bottom'].set(color=spine,linewidth=.8)
 ax.grid(axis='y',color=grid,linewidth=.7)
 ax.tick_params(colors=muted,length=0,labelsize=9,pad=7)
 ax.yaxis.set_major_formatter(FuncFormatter(lambda x,p:f'{x:,.4f}'.rstrip('0').rstrip('.')))
 ax.yaxis.set_major_locator(MaxNLocator(5))
 return ax
def save(key):
 fig.canvas.draw()
 renderer=fig.canvas.get_renderer()
 for text in fig.findobj(matplotlib.text.Text):
  if not text.get_visible() or not text.get_text():continue
  box=text.get_window_extent(renderer)
  if box.width and (box.x0<0 or box.y0<0 or box.x1>fig.bbox.x1 or box.y1>fig.bbox.y1):print('bounds',key,text.get_text())
 p=Path('figures')/(key+'_'+theme)
 fig.savefig(p.with_suffix('.png'),dpi=300,facecolor=bg,metadata={'Software':'Matplotlib'})
 if theme=='light':fig.savefig(p.with_suffix('.pdf'),facecolor=bg,metadata={'Creator':'Matplotlib','Author':None})
 plt.close(fig)
def fmt(x,metric):
 if metric=='overlap':return f'{x:.6f}'.rstrip('0').rstrip('.') if x else '0'
 return f'{x:.3f}'
def bars(ax,data,names,metric,log=False):
 vals=[data[n][metric] for n in names]
 ax.set_xticks(range(len(names)),names)
 ax.set_xlim(-.58,len(names)-.42)
 high=max(max(d['values']+[d['mean']+(d['sd'] or 0)]) for d in vals)
 if log:
  pos=[v for d in vals for v in d['values'] if v>0]
  low=10**(math.floor(math.log10(min(pos)))-.6)
  ax.set_yscale('log')
  ax.set_ylim(low,high*(high/low)**.32)
  ax.yaxis.set_major_locator(FixedLocator([10.**k for k in range(math.ceil(math.log10(low)),math.ceil(math.log10(high))+1)]))
  ax.yaxis.set_major_formatter(FuncFormatter(lambda y,p:f'{y:.8f}'.rstrip('0').rstrip('.')))
  ax.yaxis.set_minor_locator(NullLocator())
 else:low=0;ax.set_ylim(0,high*1.29)
 def coord(x,y):return ax.transAxes.inverted().transform(ax.transData.transform((x,max(y,low))))
 for i,(name,d) in enumerate(zip(names,vals)):
  mean=d['mean'];sd=d['sd'] or 0
  top=max(max(d['values']),mean+sd)
  x0,y0=coord(i-.28,low)
  x1,y1=coord(i+.28,mean)
  if y1>0:
   rad=min(.025,y1/2)
   patch=FancyBboxPatch((x0,-rad),x1-x0,y1+rad,boxstyle=f'round,pad=0,rounding_size={rad}',transform=ax.transAxes,lw=0,facecolor=colors[name],alpha=1 if name==K else .87,zorder=2)
   ax.add_patch(patch)
  ax.plot([i,i],[max(low,mean-sd),mean+sd],color=ink,lw=.95,zorder=3)
  for y in [max(low,mean-sd),mean+sd]:ax.plot([i-.062,i+.062],[y,y],color=ink,lw=.95,zorder=3)
  ax.scatter(i+np.linspace(-.15,.15,len(d['values'])),np.maximum(d['values'],low),s=23,c=ink,alpha=.72,edgecolor=bg,linewidth=.7,zorder=4,clip_on=False)
  ax.annotate(fmt(mean,metric),(i,max(top,low)),xytext=(0,8),textcoords='offset points',ha='center',color=ink,weight='bold',fontsize=9)
 ax.tick_params(axis='x',labelsize=9)
def spaced(raw,lo=.045,hi=.95,gap=.088):
 order=np.argsort(raw)
 y=np.array(raw)[order].clip(lo,hi)
 for j in range(1,len(y)):y[j]=max(y[j],y[j-1]+gap)
 y[-1]=min(y[-1],hi)
 for j in range(len(y)-2,-1,-1):y[j]=min(y[j],y[j+1]-gap)
 return y[np.argsort(order)]
def endlabels(ax,points):
 ax.set_xlim(ax.get_xlim());ax.set_ylim(ax.get_ylim());fig.canvas.draw()
 loc=[ax.transAxes.inverted().transform(ax.transData.transform((x,y))) for x,y,_,_ in points]
 for (a,b),c,(_,_,label,color) in zip(loc,spaced([v for u,v in loc]),points):
  ax.plot([a,1.015,1.04],[b,c,c],transform=ax.transAxes,color='#6E7681',lw=.7,clip_on=False,zorder=1)
  ax.plot(1.065,c,marker='s',ms=5,color=color,transform=ax.transAxes,clip_on=False)
  if label.startswith(('M4 ','L4 ')):
   ax.plot([1.006,1.048],[c,c],color=color,lw=1.5,ls=':' if label.startswith('M4') else '--',transform=ax.transAxes,clip_on=False)
  ax.text(1.094,c,label,color=ink,size=8.5,va='center',transform=ax.transAxes,weight='bold' if K in label else 'normal')
def scaling():
 series=[('A100','Dense',colors['Dense']),('A100','Pairmixer',colors['Pairmixer']),('A100',K,colors[K]),('L4',K,colors[K]),('M4',K,colors[K])]
 def rows(hw,name):return [r for r in S['rows'][hw+'/'+name+'/FP32'] if 'peak_bytes' in r]
 maxn=rows('A100',K)[-1]['N']
 xover=[]
 for baseline in ['Dense','Pairmixer']:
  times={r['N']:r['ms'] for r in rows('A100',baseline)}
  xover.append(next(r['N'] for r in rows('A100',K) if r['N'] in times and r['ms']<times[r['N']]))
 canvas(f'KBC-Net reaches {maxn:,} vertices on A100', f'FP32   ·   Seed 0   ·   One timed pass after warm-up   ·   First A100 speed advantage over Dense at {xover[0]:,} vertices and Pairmixer at {xover[1]:,}','scaling.json   ·   design.json   |   A100 PCIe except Dense at 4,096 (SXM4). Gray line = capacity. Dashed blue = L4. Dotted blue = M4 Pro.',width=15)
 for i,(metric,title) in enumerate([('ms','Forward latency'),('peak_bytes','Peak allocated memory')]):
  ax=style(fig.add_axes([.065+.487*i,.19,.345,.55]),title)
  ax.set_xscale('log',base=2);ax.set_yscale('log')
  ax.set_xlim(220,78000)
  ticks=[256,1024,4096,16384,65536]
  ax.set_xticks(ticks,[f'{n:,}' for n in ticks])
  ax.set_xlabel('Vertices',labelpad=9,color=muted)
  p=[];allv=[]
  for hw,name,color in series:
   a=rows(hw,name)
   xs=[r['N'] for r in a];ys=[r[metric]/(1e9 if i else 1) for r in a]
   allv+=ys
   ls={'M4':':','L4':'--','A100':'-'}[hw]
   ax.plot(xs,ys,lw=2.4,color=color,ls=ls,marker='o',ms=6,mec=bg,mew=1.2,zorder=3 if hw=='A100' and name==K else 2)
   if hw!='A100':ax.plot(xs,ys,'o',ms=2.2,mec='none',mfc=bg,zorder=4)
   p.append((xs[-1],ys[-1],hw+' '+name,color))
  if i:
   ax.axhline(80,color=floor,ls='--',lw=1)
   allv.append(80)
   ticks=[.01,.1,1,10,80]
   ax.yaxis.set_major_formatter(FuncFormatter(lambda y,p:f'{y:g} GB'))
  else:
   ticks=[.1,1,10,100,1000,10000,100000,1000000]
   ax.yaxis.set_major_formatter(FuncFormatter(lambda y,p:f'{y:g} ms' if y<1000 else f'{y/1000:g} s'))
  ax.set_ylim(min(allv)*.6,max(allv)*1.6)
  ax.yaxis.set_major_locator(FixedLocator([x for x in ticks if min(allv)*.6<=x<=max(allv)*1.6]))
  ax.yaxis.set_minor_locator(NullLocator())
  endlabels(ax,p)
 save('fig1_cross_hardware_scaling')
def bench():
 data=B['M4_A']
 best=max(models,key=lambda n:data[n]['agreement']['mean'])
 ratio=data['Dense']['overlap']['mean']/data[K]['overlap']['mean']
 canvas(f'{best} leads on agreement. KBC-Net reduces mean overlap by a factor of {ratio:,.0f} versus Dense',
 'M4 Pro   ·   FP32   ·   Three seeds per method   ·   72 test cases   ·   Dots show seeds. Whiskers show one sample standard deviation.',
 'benchmarks.json   ·   frozen.json   ·   design.json   |   Log scale for overlap. Zero values appear at the lower boundary.',height=8.8,width=15)
 for i,(m,title) in enumerate([('rmsd','Kabsch RMSD   ↓'),('agreement','Distance agreement   ↑'),('contacts','Near-pair recovery   ↑'),('overlap','Overlap rate (%)   ↓')]):
  ax=style(fig.add_axes([.066+.50*(i%2),.565-.408*(i//2),.41,.262]),title)
  bars(ax,data,models,m,m=='overlap')
 save('fig2_symmetric_baselines_benchA')
def public():
 winners=[min(main,key=lambda n:B['L4_'+task][n]['rmsd']['mean']) for task in ('R1','R2')]
 title=f'{winners[0]} has the lowest RNA RMSD. {winners[1]} has the lowest QM9 RMSD.'
 a,b=[P['splits'][k]['counts']['test'] for k in ('R1','R2')]
 canvas(title,f'NVIDIA L4   ·   FP32   ·   Three seeds   ·   {a} experimental structures and {b} molecular graphs   ·   Mean and sample standard deviation','benchmarks.json   ·   public.json   |   Proper rotations only. The RNA comparison uses C4′ coordinates. QM9 uses all atoms.')
 for i,t in enumerate(['RCSB RNA   /   RMSD (Å)   ↓','QM9   /   RMSD (Å)   ↓']):
  bars(style(fig.add_axes([.065+.49*i,.205,.41,.526]),t),B[['L4_R1','L4_R2'][i]],main,'rmsd')
 save('fig3_real_public_benchmarks')
def falsifier():
 data=B['M4_D'];a=B['M4_A']
 best=min(models,key=lambda n:data[n]['dist']['mean'])
 canvas(f'{best} has the smallest relative distance error on the rank-12 target',
 'M4 Pro   ·   FP32   ·   32 falsifier cases   ·   Three seeds per method except the single archived GMT-v1 and BMH-Net falsifier runs',
 'benchmarks.json   ·   design.json   ·   frozen.json   |   Frontier lines connect methods with no competitor that improves both axes.',width=16,height=6.4)
 ax=style(fig.add_axes([.047,.25,.35,.49]),'Relative distance error   ↓')
 bars(ax,data,models,'dist')
 ref=D['thresholds']['floors']['smacof_dist']
 ax.axhline(ref,color=floor,lw=1.2,ls='--',zorder=4)
 ax.text(0,-.26,f'SMACOF reference  {ref:.3f}   (dashed)',transform=ax.transAxes,color=muted,size=9)
 for j,(metric,title) in enumerate([('peak_mib','Training memory (GiB)'),('latency_ms','Latency at N = 256 (ms)')]):
  ax=style(fig.add_axes([.462+.275*j,.25,.16,.49]),'Agreement   ↑')
  points=[]
  for name in models:
   x=a[name][metric]['mean']/(1024 if not j else 1);y=a[name]['agreement']['mean']
   points.append((x,y,name,colors[name]))
   ax.plot(x,y,'o',ms=8,mew=1.2,mec=bg,c=colors[name],zorder=3)
  front=[]
  for x,y,*_ in sorted(points):
   if not front or y>front[-1][1]:front.append((x,y))
  ax.plot(*zip(*front),lw=1.5,color=muted,zorder=2)
  ax.margins(.12,.17)
  ax.set_xlabel(title,color=muted,labelpad=11)
  ax.xaxis.set_major_locator(MaxNLocator(4))
  endlabels(ax,points)
 save('fig4_falsifier_and_pareto')
if __name__=='__main__':
 for theme,palette in [('dark',('#141618','#F3F5F7','#9EA4AE','#262A30','#343A42','#9EA4AE')),('light',('#FFFFFF','#111317','#5A606B','#E6E8EC','#C8CDD5','#6B7280'))]:
  bg,ink,muted,grid,spine,floor=palette
  import sys
  for fn in (scaling,bench,public,falsifier):
   if len(sys.argv)==1 or fn.__name__ in sys.argv:fn()
