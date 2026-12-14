"""Float only. Use the existing .763 solution as a warm start for new visibility."""
import sys
import polish
from pathlib import Path
src=sys.argv[2] if len(sys.argv)>2 else '../qutrit-conditional-harmonics/h763.npz'
v=float(sys.argv[1])
P=polish.load(v)
for t,(a,f) in enumerate(((.85,1e-12),(.6,1e-10),(.97,1e-12),(.75,1e-13))):
    try:
        polish.polish(P,src,'h'+sys.argv[1].split('.')[1]+'_w'+str(t),a,f,15)
    except Exception as e: print('failed',type(e),str(e),flush=True)
