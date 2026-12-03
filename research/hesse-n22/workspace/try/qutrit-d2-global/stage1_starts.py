import sys; sys.argv=['x','10','2']
import numpy as np
from stage1_full import *
for i,k in enumerate(KINDS):
    try:
        R0,real=first(k,np.random.default_rng(1000+i)); print("%-22s ok real=%s v2=%.6f resid %.1e"%(k,real,value(R0,2.0),abs(R0.T@R0.conj()-3*np.eye(3)).max()))
    except Exception as e: print(k,"FAILED",repr(e))
