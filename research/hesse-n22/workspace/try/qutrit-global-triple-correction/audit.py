"""Replay stored summary statistics without running the optimization."""
import csv
from math import cos,pi
def read(name):return list(csv.DictReader(open(name+'.csv')))
v=(1+4*cos(pi/9))/6
b={x['name']:float(x['best'])for x in read('balance')}
n=0
for f in ['scores','atlas','paths']:
    r=read(f)
    t=[x for x in r if float(x['final'])<v-1.e-8]
    print(f,len(r),'initial misses',sum(float(x['initial'])<v-1.e-8 for x in r),'after rotations',len(t))
    for x in t:
        assert f=='paths'
        assert b[x["name"]]<(1-v)/3
        print(x['name'],'balanced',1-3*b[x["name"]])
    assert max(float(x['frame'])for x in r)<2.e-11
    assert max(float(x['unitarity'])for x in r)<2.e-13
    n+=len(r)
assert n==12326
print('completed',n)
