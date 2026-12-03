"""Summarize accepted certificate ranges without running the fitting software."""
from fractions import Fraction as F
from pathlib import Path
import json
root=Path(__file__).resolve().parent
def accepted():
    result=[(F('.71'),F(0),F('.352')),(F('.71'),F('.625'),F(1))]
    for folder in ('default/profiles','pair/profiles','independent/profiles','transport/verified','refined/verified','transport/slope_verified'):
        for p in (root/folder).glob('*.json'):
            d=json.loads(p.read_text())
            result.append(tuple(F(d[k]) for k in ('v','ml','mh')))
    return result
def merged(v):
    out=[]
    for a,b in sorted((a,b) for level,a,b in accepted() if level>=v):
        if out and a<=out[-1][1]:out[-1][1]=max(out[-1][1],b)
        else:out.append([a,b])
    return out
if __name__=='__main__':
    for v in ('.707','.7075','.708','.71'):
        print(v,[(str(a),str(b)) for a,b in merged(F(v))])
