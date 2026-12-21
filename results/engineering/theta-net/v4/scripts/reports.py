# (c) 2026 Vlad-Andrei Pomirleanu
"""Freeze the numerical tables from the enrolled measurements."""
from summary import *
from checks import checked_strings
def scalar(z,places=5):
    if z is None:return '—'
    if isinstance(z,bool):return 'yes' if z else 'no'
    if isinstance(z,int):return f'{z:,}'
    if isinstance(z,str):return z
    if z==0:return '0'
    if abs(z)<1.e-4:return f'{z:.3e}'
    if abs(z)>=10000:return f'{z:,.0f}'
    return f'{z:.{places}f}'.rstrip('0').rstrip('.')
def table(head,rows):
    fmt=lambda row:'| '+' | '.join(str(v) for v in row)+' |'
    return '\n'.join([fmt(head),fmt(['---']*len(head)),*(fmt(r) for r in rows)])
def write_results():
    d=read(OUT);q=read(QUAL);c=d['cases']
    def m(k):return c[k]['models'][THETA]['mean']
    def save(p,s):
        checked_strings(s)
        path=ROOT/p
        if path.exists():
            ensure(path.read_text()==s+'\n','Existing publication differs')
            return
        path.write_text(s+'\n')
    steps=d['steps'][THETA]
    measures=m('M4/1048576')
    chain=m('R1/continuity');mol=m('R2/continuity')
    notes=[]
    add=notes.append
    add(CREDIT)
    add('# Θ-Net v4 measurements')
    add(f'The experiment used {len(d["fits"])} fits on a single Apple M4 Pro. Each entry below averages three independently initialized states. The measurements cover {len(c)} held-out cases across seven task variants. All learned operators contain {NW:,} coefficients. Charging the same shared numerical controls to every family gives {d["controls"]["registered"]:,} registered scalars per family.')
    add('## Main findings')
    add(f'The complete supervised update on 1,048,576 measured training vertices took {steps["seconds"]:.4f} s on average. Its maximum active buffer size was {steps["max_active"]/1.e6:.2f} MB. The Adam update changed the weights in each measured state. Every update reached all {steps["minimum_live_blocks"]} parameter blocks. The corresponding held-out surface had RMSD {measures["rmsd"]:.5f} and dRMSD {measures["drmsd"]:.5f} in scan units.')
    a=m('M2/genome')
    add(f'The genome reconstruction contains 1,000,000 physical bins. Of these, {int(a["measured_loci"]):,} have retained contact support. Independent imaging covers {int(a["probes"]):,} probes and {int(a["fish_pairs"]):,} intrachromosomal probe pairs. Spearman ρ was {a["rho"]:.4f} and Pearson r was {a["pearson"]:.4f}. These correlations describe the measured subset. There is no experimental coordinate claim for the other loci.')
    add(f'On R1 the mean reflection rate was {100*chain["reflected"]:.2f}% and the mean grouped hit count was {chain["hits"]:.2f}. The call-matched expectation was {chain["uniform"]:.2f}. R2 bond MAE was {mol["bond_mae"]:.6f} Å. A covalent decision can preserve local handedness while the complete shape still favors an improper alignment.')
    missed=[k for k,v in d['thresholds'].items() if not v['passed']]
    add('The recorded thresholds missed were '+', '.join(missed)+'.' if missed else 'All registered numerical thresholds in the table passed.')
    add('The two dense families reached the limit of a private Metal heap. Deliberate exhaustion of physical host memory would have violated the combined guard. The portable SM75 implementation remains unexecuted on this machine.')
    add('## Registered thresholds')
    add(table(['Quantity','Observed','Relation','Threshold','Outcome'],[(k,scalar(v['value'],7),v['comparison'],scalar(v['threshold'],7),'Met' if v['passed'] else 'Missed') for k,v in d['thresholds'].items()]))
    add('Rates in the threshold table are fractions. A replay pass establishes agreement with the saved experiment, including its misses. The pass criterion for a scientific measurement remains the threshold in its own row.')
    add('## M1 · Cellular assemblies')
    add('The first variant uses one representative site per polymer unit. The second retains non-water heavy atoms and resolves alternate sites by occupancy. Distances are in Å. Each interface call joins different chains and has length below 8 Å. Agreement averages four strict distance bands on all reference pairs below 15 Å.')
    rows=[]
    for k,item in c.items():
        if not item['task'].startswith('M1'):continue
        for model0 in FAMILIES:
            a=item['models'][model0]
            vals=[item['task']+' '+item['slug'],f'{item["sites"]:,}',model0]
            if a['status']!='complete':rows.append(vals+['Heap limit']+['—']*5);continue
            av=a['mean']
            rows.append(vals+[scalar(av[u]) for u in ['rmsd','agreement','interface_f1','bond_mae','reflected','clash']])
    add(table(['Assembly','Sites','Family','RMSD','Agreement','Interface F1','Bond MAE','Reflection','Clash'],rows))
    add('### Family separation')
    add('The split contains distinct complex families. The pairwise audit uses unique observed sequences, global alignment and the length of the longer sequence in the denominator. The first maximum includes short chains. The second includes pairs with both chains at least 30 units long. The acceptance check uses the first maximum.')
    add(table(['Structures','Like-type pairs','Maximum identity','Both lengths ≥ 30'],[(' / '.join(v['assemblies']),v['compared'],scalar(v['maximum']),scalar(v['maximum30'])) for v in d['series']['pairs']]))
    add('## M2 · Chromatin geometry')
    add('The chromosome folds use native restriction-fragment positions remapped to physical GRCh38 bins. The 1 kb and 3 kb grids are aggregations of fragment observations. The excluded genomic band spans 180 through 1,300 kb. Imaging scores use physical probe intervals. The single-chromosome test cases are disjoint from the development chromosomes. The genome case includes those development chromosomes and tests masked contacts and independent imaging within the same genome.')
    def grid(tag,columns):
        result=[]
        for k,it in c.items():
            if it['task']!=tag:continue
            for name in FAMILIES:
                cell=it['models'][name]
                if cell['status']!='complete':continue
                result.append([it['slug'],f'{it["sites"]:,}',name]+[scalar(cell['mean'].get(u),6) for u in columns])
        return result
    add(table(['Case','Loci','Family','ρ','r','Probe MAE (nm)','Loop F1','Hits','Expected','Excess','Clash'],grid('M2',['rho','pearson','fish_mae_nm','loop_f1','loop_hits','expected','excess','clash'])))
    add(table(['Case','Supported loci','Probes','Probe pairs','True loop pixels','Calls','Eligible pixels'],[[it['slug']]+[scalar(m(k)[j],1) for j in ('measured_loci','probes','fish_pairs','loop_pairs','loop_calls','eligible')] for k,it in c.items() if it['task']=='M2']))
    add('## M3 · Amorphous silicon')
    add('The coordinate reference is a published relaxed physical simulation. Nested central crops preserve the observed atomic positions. RDF error integrates absolute differences over 0–15 Å. Strain averages the longitudinal residual in each 10 Å spatial cell, then takes a population-weighted root mean square. The axial column gives the unpooled root mean square on the same long spans.')
    add(table(['Crop','Atoms','Family','RMSD (Å)','Bond MAE (Å)','RDF L1 (Å)','Relative RDF','Strain','Axial'],grid('M3',['rmsd','bond_mae','rdf_l1','rdf_relative','strain','axial_rms'])))
    add('## M4 · Surface metrology')
    add('The points are original measured scan vertices. Connectivity comes from the quotient of the oriented triangle mesh. RMSD uses a proper rigid alignment. The dRMSD calculation visits every unordered pair. The angle statistic averages the dot products of oriented vertex normals with defined reference direction.')
    add(table(['Scan order','Vertices','Family','RMSD','dRMSD','Normal cosine','Normal sites'],grid('M4',['rmsd','drmsd','normal_cosine','normal_sites'])))
    add('### Full supervised update on the training scan')
    add('Every measured update begins at a selected fitted state and uses a fresh Adam state. Each diagnostic update is discarded after measurement. The step clock includes the full gradient and optimizer. The inclusive clock also includes the observed graph preparation, label alignment, view construction and state allocation. The raw archive decoder runs separately.')
    add(table(['Family','Step (s)','Sample SD (s)','Inclusive (s)','Peak active (GB)','Combined high water (GB)'],
       [[k,scalar(v['seconds']),scalar(v['sd']),scalar(v['inclusive']),scalar(v['max_active']/1.e9),scalar(v['max_combined']/1.e9)] for k,v in d['steps'].items()]))
    add('Native active storage counts the two 16 MiB arenas, weights, gradients and rotated coefficients. Array computations use the peak active allocator counter. The separate process limit charges resident high water, the native reservation, active arrays and their cache. Unified pages can be counted twice. The reported process peaks are conservative.')
    add('### Measured allocation boundary')
    add(table(['Family','Largest completed order','First failed order','Bytes per pair','Heap cap (bytes)'],[[k,d['heap'][k],d['heap'][k]+1,128 if k==DENSE else 64,f'{BUDGET:,}'] for k in PAIRS]))
    add('The combined guard leaves a fixed 1.25 GB for the host, cache and auxiliary buffers. The remaining 8.00 GB, rounded down to the device page size, defines a reproducible private heap. These are allocation limits under the registered memory policy. The 24 GB machine could support other limits under a different policy.')
    add('Both pair tables must coexist. Their leading dimensions round up to multiples of eight. At the first failed order the Metal heap refused the second allocation. Each larger order is explicitly censored in the case records. Timing and score tables omit unavailable measurements.')
    add('## R1 and R2 · Continuity')
    add('An R1 hit has separation of at least 12 symbols and distance below 8 Å. Identical observed inputs share one prediction. A pair is positive if it is positive in any reference for that input. Hit counts and call-matched expectations average the three complete grouped evaluations.')
    rows=[]
    for name in FAMILIES:
        a=c['R1/continuity']['models'][name]['mean'];b=c['R2/continuity']['models'][name]['mean']
        rows.append([name]+[scalar(a[v],6) for v in ('rmsd','reflected','hits','calls','uniform','f1')]+[scalar(b['rmsd']),scalar(b['bond_mae'],6)])
    add(table(['Family','R1 RMSD','Reflection','Hits','Calls','Expected','Micro-F1','R2 RMSD','R2 bond MAE'],rows))
    add('### Individual states')
    rows=[]
    for tag in ('R1','R2'):
        for row in read(TRIALS/tag/'continuity.json')['rows']:
            if row['model']!=THETA or row['ablation']:continue
            a=row['metrics']
            rows.append([tag,row['seed']]+[scalar(a.get(v),6) for v in ('rmsd','reflected','hits','calls','uniform','f1','bond_mae')])
    add(table(['Task','Seed','RMSD','Reflection','Hits','Calls','Expected','Micro-F1','Bond MAE'],rows))
    add('## Contribution of the fitted correction')
    add('The zero-correction column uses the shared physical initializer and complete geometric readout with every learned displacement set to zero. The fitted column averages three Θ-Net v4 states. A negative change favors the fit on RMSD and bond error. A positive change favors the fit on rank correlation or F1. The archives contain all three unaligned point sets and their site indices.')
    rows=[]
    for k,it in c.items():
        fields=['rho','loop_f1'] if it['task']=='M2' else ['rmsd','f1'] if it['task']=='R1' else ['rmsd','bond_mae'] if it['task']=='R2' else ['rmsd']
        for field in fields:
            z=it['geometric'][field];v=m(k)[field]
            rows.append(['['+k+']('+it['coordinates']+')',field,scalar(z,7),scalar(v,7),f'{v-z:+.7f}'])
    add(table(['Case and coordinates','Statistic','Zero correction','Fitted','Change'],rows))
    add('## Paired removal of geometric terms')
    add('Each row uses the same three coefficient files. The reported change is the ablated value minus the complete value. Lower RMSD and reflection are preferable. Higher contact F1 and Spearman ρ are preferable. Covalent removal applies to tasks with a signed covalent decision.')
    rows=[]
    for k,it in c.items():
        for field in (['rho','loop_f1'] if it['task']=='M2' else ['rmsd','reflected','f1'] if it['task']=='R1' else ['rmsd','reflected'] if it['task'].startswith('M1') else ['rmsd']):
            base=m(k)[field];vals=[]
            for ablation in ABLS:
                h=it['models'].get(tag_key(THETA,ablation))
                vals.append('—' if h is None else f'{h["mean"][field]-base:+.6f}')
            rows.append([k,field,scalar(base,6),*vals])
    add(table(['Case','Statistic','Complete','No local pivots','No signed jump','No chirality'],rows))
    add('## Forward times')
    add('Seconds per complete case. Preparation starts with decoded observations. It includes the geometric initializer, site and sparse inputs, family-specific views, learned operator and final refinement. Scoring and disk access are outside the clock. The operator column isolates the learned map. Each entry averages three states.')
    rows=[]
    for k,it in c.items():
        if it['task'] in ('R1','R2'):continue
        for name in FAMILIES:
            a=it['models'][name]
            if a['status']!='complete':continue
            t=a['time']
            rows.append([k,name,scalar(t['input_s']+t['view_s']),scalar(t['core_s']),scalar(t['end_to_end_s']),scalar(a['sd_time']['end_to_end_s'])])
    add(table(['Case','Family','Inputs (s)','Operator (s)','End to end (s)','Sample SD (s)'],rows))
    add('## Verification and scope')
    add(f'The numerical tangent rank lower bound is {q["rank"]["sum"]:,} at {q["rank"]["sites"]:,} sites. This calculation covers the last twenty routed blocks. A nonzero gradient in each block is a separate observation. Neither result establishes full column rank of the complete coefficient vector.')
    add(f'The arithmetic checks used {q["unit_count"]:,} cases across three backends, {len(q["corruptions"]):,} distinct corruption tests and two states separated by 160 updates. See [the qualification record](results/phase1/qualification.json) for the phase-specific spectra, residual trace, direct stress evaluations, tile witnesses and memory receipts.')
    add('The collection is small at the level of physical sources. Multiple orders of the same scan and atomic configuration are correlated. The three seeds measure optimization variability. No population-level inference follows from these three fits alone.')
    add('The complete case records retain all seed measurements, state checksums, censored orders and coordinate digests. The [machine-readable aggregate](results/theta_v4_measurements.json) gives standard deviations for each scalar outcome.')
    save('RESULTS_THETA_V4.md','\n\n'.join(notes))
