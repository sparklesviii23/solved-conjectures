import sys, json
sys.path.insert(0,'.')
dps=int(sys.argv[1]); dec=len(sys.argv)>2
import certify_iv as C
C.iv.dps=dps; C.mp.dps=dps; C.DPS=dps; C.PI=C.iv.pi; C.HALF=C.iv.mpf(1)/2
if dec:
    orig=C.I
    C.I=lambda v: C.iv.mpf(repr(v)) if isinstance(v,float) else orig(v)
for fn in ['best_config_su2.json','best_config_chiamp.json']:
    rep,ells=C.certify(fn,do_gauge=False)
    print(dps,'decimal' if dec else 'binary',fn,{k:C.s(v,22) for k,v in ells.items()})
