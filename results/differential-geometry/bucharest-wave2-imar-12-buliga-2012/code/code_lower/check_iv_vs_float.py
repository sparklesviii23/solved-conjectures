import sys, json, numpy as np
sys.path.insert(0, '.')
import certify_iv as C, heis1 as H, perturb as P
from mpmath import mp
for fn in ['best_config_su2.json','best_config_chiamp.json']:
    Cf=[np.array(p) for p in json.load(open(fn))['config']]
    Ci=[[C.I(v) for v in p] for p in json.load(open(fn))['config']]
    worst=0
    for name,Yv in C.PERTS.items():
        Yf=P.make_Yfun(*Yv)
        for i,j in H.pairs(6):
            G=C.geod(C.mul([-v for v in Ci[i]],Ci[j]))
            a=float(C.mid(C.D1(Ci[i],Ci[j],Yv,G))); b=H.D1(Cf[i],Cf[j],Yf,200)
            worst=max(worst,abs(a-b))
    print(fn,'max |D1_closedform_iv - D1_gauss200_float| =',worst)
