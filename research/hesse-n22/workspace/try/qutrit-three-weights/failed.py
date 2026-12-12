"""Reproduce the rejection of a near-boundary fit without relying on search code."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify3 import *
data=load(Path(__file__).resolve().parent/'long.7325.gz')
net=err3(data,True)
print('target',data['v'],'net',net,'decimal',float(net),flush=True)
assert net<0
