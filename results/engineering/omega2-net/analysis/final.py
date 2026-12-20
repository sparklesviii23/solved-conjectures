# (c) 2026 Vlad-Andrei Pomirleanu
import subprocess,sys,json
from pathlib import Path
from combined import collect,report
from verify_omega2 import build,read,require
from audit import audit
write='--write' in sys.argv
audit()
for name in ('retry','r2','extended','large'):
    subprocess.run(['shasum','-a','256','-c','results/'+name+'.sha256'],check=True)
s=collect()
require(set(s["groups"])=={'M4_A','M4_D','L4_A','L4_D','L4_R1','L4_R2'})
for label,methods in s['groups'].items():
    seeds=methods['Ω²-Net']
    require(set(seeds)=={0,1,2})
    if label=='L4_R1':require(all(x['pairs']==52 for x in seeds.values()))
text=build()+"""
## Qualification and scope

The three comparisons with Metal passed all 18 initialized and 18 fitted cases. MLX CPU passed separately. The earlier fitted failure remains in the development table. The first L4 batch expired after 4,400 seconds. All three original R2 processes reached the 240-second deadline. The R2 retry used a 700-second deadline and the same 60-second update clock. The tables include the separately recorded retries. The primary numerical lock remains unchanged. The first A100 process at order 65,536 expired after 150 seconds. The retry allowed 680 seconds with the same three timed updates.

The restricted support uses supplied edges and chain neighbors. The model ranks available candidates within that support. Graph timing covers the objective and derivatives. It excludes optimizer work. The small-order replay target of 8 ms failed on L4.

"""+report(write)
text+="\n## Scaling observations\n\n| Device | Order | Forward ms | Forward GB | Update ms | Update GB |\n|---|---:|---:|---:|---:|---:|\n"
for hw,grid in s['grids'].items():
    for n,r in sorted(grid.items()):
        vals=[format(r[f]/(1e9 if f.endswith('bytes') else 1),'.5g') if r.get(f) else '—' for f in ('ms','peak_bytes','step_ms','step_peak_bytes')]
        text+=f"| {hw} | {n} | "+" | ".join(vals)+" |\n"
text+="\n## R1 groups by input digest\n\nEach row pools cases with identical input arrays within one seed.\n\n| Seed | Digest prefix | Cases | Hits | Calls | Pairs | Expected uniform hits |\n|---|---|---:|---:|---:|---:|---:|\n"
for label,groups in s['distinct'].items():
    for k,r in groups.items():
        text+=f"| {label.split('/')[-1]} | {k[:16]} | {r['n']} | {r['hits']} | {r['calls']} | {r['pairs']} | {r['uniform_hits']:.5g} |\n"
dest=Path("RESULTS_OMEGA2_COMPLETE.md")
if write:dest.write_text(text)
require(dest.read_text()==text)
print("Combined report verified")
