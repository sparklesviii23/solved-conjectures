"""Negative controls for the integer proof, using no numerical dependencies."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import verify as v
from copy import deepcopy
f=Path(__file__).resolve().parent
data=v.json.loads(v.gzip.decompress((f/'proof.gz').read_bytes()))
def edit(k):
    t=deepcopy(data[0])
    if k==0:t[2][0][2]=-1
    if k==1:t[2][0][1]=[[[0,0]]*3]*3
    if k==2:t[2][0][0][0]=6
    if k==3:t[3][0][0]=9999999
    if k==4:t[3][0][1]=1
    if k==5:t[1][0]=[[0,0]]*3
    if k==6:t[1][0]=[[0,0],[0,0],[1,0]]
    if k==7:t[2]=[]
    try:v.one(t)
    except AssertionError:return
    raise AssertionError(('accepted corruption',k))
for k in range(8):edit(k)
print('eight corruptions rejected')
print('PASS')
