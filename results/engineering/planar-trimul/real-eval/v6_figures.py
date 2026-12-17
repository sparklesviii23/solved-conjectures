"""© 2026 Vlad-Andrei Pomirleanu. Generate plots from the archived v6 measurements."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0,str(Path('../experiments').resolve()))
import make_figures_benchmarks as b
from v6_summary import read
from matplotlib.ticker import PercentFormatter,NullLocator

data=read('v6_summary')
raw=read('phase2_folding')['draws']
if Path('results/v6_scores.json').exists():
    raw.update(read('v6_scores'))


def figure(title,subtitle):
    fig=b.plt.figure(figsize=(10.5,5.9))
    b.heading(fig,t,title,subtitle)
    return fig


def panel(fig,rect,title):
    ax=fig.add_axes(rect)
    b.frame(ax,t)
    ax.set_title(title,loc='left',fontsize=10.5,fontweight='bold',pad=8)
    return ax


def finish(fig,stem,note):
    b.footnote(fig,t,note)
    fig.savefig(f'../figures/v6_real_{stem}_{mode}.png',dpi=300)
    b.plt.close(fig)


def folding():
    arms=['h2_r16','v6_hankel_g8_r16','v6_wormhole_r16','v6_reverse_wormhole']
    labels=['Phase 2','Hankel','Hankel + links','Reverse + links']
    colors=[t['ink2'],c[0],c[2],c[1]]
    fig=figure('Structure agreement with frozen Nucleo v1.0.4',
        'Six RNAs, five matched draws per RNA. Dynamic links promote far-field blocks at block 24. Reverse uses rank 12, then rank 24.')
    rows=[data['arms'][a] for a in arms]
    for i,(name,values) in enumerate([
        ('Mean TM-score against stock',[r['stock_tm']['mean'] for r in rows]),
        ('Mean C1′ RMSD against stock (Å)',[r['stock_rmsd']['mean'] for r in rows]),
        ('9YN7 draw 0, C1′ RMSD against stock (Å)',[raw[f'9YN7_{a}_0']['stock_rmsd'] for a in arms]),
        ('Draws with additional clashes',[r['clashes']['positive'] for r in rows])]):
        ax=panel(fig,[.052+.497*(i%2),.57-.427*(i//2),.421,.24],name)
        ax.set_xlim(-.5,3.5)
        ax.set_ylim(0,1.22*max(1,max(values)))
        ax.set_xticks(range(4),labels,fontsize=8.5)
        if i==3:
            ax.yaxis.set_major_locator(b.plt.MaxNLocator(integer=True))
        for j,y in enumerate(values):
            if y:
                b.vbar(ax,j,y,.47,colors[j],t)
            ax.annotate(str(y) if i==3 else f'{y:.4f}' if i==0 else f'{y:.3f}',(j,y),
                        xytext=(0,4),textcoords='offset points',ha='center',fontsize=9)
    finish(fig,'folding','Phase 2 uses one group at rank 16. The three v6 arms use eight groups and DC separation. Sources: phase2_folding.json and v6_scores.json')


def attention():
    fig=figure('Split softmax in triangle attention',
        'Frozen Nucleo, five RNAs and six blocks. The timing test uses shared keys. Query-dependent selection adds cubic work.')
    a=panel(fig,[.085,.57,.60,.24],'Relative Frobenius error against FP32 Flash, mean over both orientations')
    a.set_yscale('log')
    a.set_xticks([16,32,64])
    a.set_xlim(14,68)
    a.set_xlabel('Exact keys per query')
    a.set_yticks([2,4,8,16,32])
    a.yaxis.set_major_formatter(PercentFormatter(1,0))
    a.yaxis.set_minor_locator(NullLocator())
    ends=[]
    for j,kind in enumerate(['oracle','proxy','shared']):
        for k,feature in enumerate(['taylor','positive']):
            vals=[np.mean([data['attention'][f'{side}_{kind}_{feature}_{count}']['mean'] for side in ['start','end']]) for count in (16,32,64)]
            col=c[[0,2,1,4,6,3][2*j+k]]
            b.plot_series(a,t,[16,32,64],vals,col,dashed=bool(k))
            ends.append((64,vals[-1],kind.title()+' / '+feature.title()+f'   {vals[-1]:.2%}',col))
    lo,hi=a.get_ylim()
    a.set_ylim(lo/1.6,hi*2)
    b.line_end_labels(a,t,ends,1.24)
    gpu=next(g for g,v in data['bench'].items() if any('mode' in r for r in v))
    a=panel(fig,[.085,.14,.60,.235],f'{gpu}, median FP16 time per attention head (ms)')
    a.set_xscale('log',base=2)
    a.set_yscale('log')
    a.set_xticks([256,512,1024,2048,4096,8192],[f'{2**i:,}' for i in range(8,14)])
    a.set_xlim(222,9900)
    a.set_xlabel('Sequence length')
    a.set_yticks([.1,1,10,100,1000,10000],['0.1','1','10','100','1,000','10,000'])
    a.yaxis.set_minor_locator(NullLocator())
    ends=[]
    for j,name in enumerate(('flash','shared')):
        x,y=zip(*sorted((r['n'],r['ms']) for r in data['bench'][gpu] if r.get('mode')==name and r.get('finite')))
        b.plot_series(a,t,x,y,c[j])
        slope=np.polyfit(np.log(x),np.log(y),1)[0]
        ends.append((x[-1],y[-1],['Flash','Shared top-32'][j]+f'   slope {slope:.2f}',c[j]))
    b.line_end_labels(a,t,ends)
    finish(fig,'fb_triattn','Rank-12 bias. Timing includes shared key selection and randomized bias factorization. Source: v6_summary.json')


if __name__=='__main__':
    for mode,t in b.THEMES.items():
        b.style(t)
        c=t['series']
        if 'v6_reverse_wormhole' in data['arms']:
            folding()
        if data['attention'] and data['bench']:
            attention()
