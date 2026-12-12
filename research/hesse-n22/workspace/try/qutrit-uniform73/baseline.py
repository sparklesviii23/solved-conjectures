"""Reevaluate the 73/100 candidate with the earlier incident-rectangle fit."""
import os,sys
import numpy as np
from cert import ROOT,load
sys.path.insert(0,str(ROOT.parent/'qutrit-joint-envelope'))
from proposal import fit
if __name__=='__main__':
    v,T=load('t73.gz')
    os.environ['LPITERS']='60'
    print(fit(np.array(T,float),float(v),.4,.405,10,10,save=True)[:2])
