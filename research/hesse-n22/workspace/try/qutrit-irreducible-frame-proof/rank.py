import sys,json
from pathlib import Path
import numpy as np
here=Path(__file__).resolve().parent
sys.path.insert(0,str(Path.home()/'.gemini/antigravity/brain/58b2795f-e44a-4123-8409-43c381cac4cc/scratch'))
import test_full_arsenal_lp as gates
import torture_D3_D2 as td
f=np.load(here.parent/'qutrit-whole-frame-budget/cases.npz')
valid=[]
for i,name in enumerate(f['names']):
 c,r,y=[f[f'{i}{s}'] for s in 'cRY']
 if c.max()>td.C_MAX or np.trace(y,axis1=1,axis2=2).real.max()>10/3+1e-10 or not gates.check_all_gates(c,r,y):continue
 _,rows,p,*_=td.deg1_rows_pairmerged(c,r,y,single_top=False)
 valid.append((float(p@rows[:,-1]),str(name),i))
valid.sort(reverse=True)
(here/'ranking.json').write_text(json.dumps(valid,indent=2))
print('pass',len(valid),'top',valid[:4])
