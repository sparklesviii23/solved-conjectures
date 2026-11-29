"""Produce schedule summary, including a known-pair ideal noise target."""
import csv
from pathlib import Path
from scipy.special import ndtri
import numpy as np
base=Path(__file__).parent
with (base/'cases.csv').open() as f:
    cases=list(csv.DictReader(f))
with (base/'offgrid-witnesses.csv').open() as f:
    prof=list(csv.DictReader(f))
fields=['schedule','nuisance','cases','grid_min_mHz','grid_median_mHz','grid_max_mHz',
        'offgrid_witness_mHz','tie_drift_per_world_mHz','known_pair_error_at_1mHz_pct',
        'max_site_noise_for_5pct_error_mHz_at_360_pairs']
with (base/'summary.csv').open('w') as f:
    w=csv.writer(f); w.writerow(fields)
    for r in prof:
        key=(r['schedule'],r['nuisance'])
        p=[float(c['residual_mHz_rms']) for c in cases if (c['schedule'],c['nuisance'])==key]
        d=float(r['residual_mHz_rms'])
        w.writerow([*key,len(p),min(p),np.median(p),max(p),d,
                    r['tie_drift_per_world_mHz_rms'],r['best_case_pair_error_pct'],
                    d*np.sqrt(360)/(2*np.sqrt(2)*ndtri(.95))])
print((base/'summary.csv').read_text())
