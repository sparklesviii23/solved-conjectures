"""Rationalize fitted tables for independent exact checking."""
import json
import os
import sys
from fractions import Fraction as F
from pathlib import Path

here = Path(__file__).resolve().parent
prior = here.parents[1]/'free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz'
sys.path.insert(0,str(prior))
sys.path.append(str(here.parent/"pair"))
from verify_independent import verify

def round_profile(source, pad, collect=False, modes="", target=None):
    d=json.loads(source.read_text())
    data={k:d[k] for k in ['v','ml','mh','nodes']}
    v,ml,mh=(F(str(d[key])) for key in ['v','ml','mh'])
    old_v=v
    if target is not None:
        v=target
    scale=10**10
    eta=round(d['retention']*scale)
    P=[str(F(i,3*(len(d['P'])-1))) for i in range(len(d['P']))]
    S=[str(F(round(s*scale),scale)) for s in d['S']]
    S[0]=str(ml)
    S[-1]=str(max((3/(1-v)-2)*mh,(3/(1-old_v)-2)*mh))
    rows=[]
    adjust_b={}
    if adjustments:=os.environ.get('ADJUST_B'):
        for item in adjustments.split(';'):
            key,value=item.split('=')
            adjust_b[tuple(map(int,key.split(',')))]=F(value)
    for i in range(len(d['nodes'])):
        row=[round(x*scale) for x in d['coefs'][7*i:7*i+7]]
        row[0]-=round(scale*pad)
        row[1]-=round(scale*adjust_b.get(tuple(d['nodes'][i]),F(0)))
        row[5]=max(row[5],eta-row[4])
        rows.append(row)
    mu,nu,_=d['coefs'][-3:]
    data.update(local=bool(int(os.environ.get("LOCAL","0"))),v=str(v),ml=str(ml),mh=str(mh),pinched=source.name.startswith(("pinch_","switch_")),switched=source.name.startswith("switch_"),P=P,S=S,scale=scale,values=rows,
                multipliers=[str(F(round(x*scale),scale)) for x in (mu,nu,d['polar'])]+[str(F(eta,scale))])
    if modes:
        from refine import refine
        data=refine(data,modes)
    if collect:
        counterexamples=[]
        try:
            verify(data,counterexamples)
        finally:
            source.with_suffix('.cuts.json').write_text(json.dumps(counterexamples))
        if counterexamples:
            return
    else:
        verify(data)
    out=here/'profiles'/('exact_'+(str(v).replace('/','-')+'_' if target else '')+source.name)
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(data,separators=(',',':'))+'\n')
    print(out.name, flush=True)

if __name__=='__main__':
    argv=sys.argv[1:]
    pad=1.5e-5
    if argv[0]=='--pad':
        pad=float(argv[1])
        del argv[:2]
    collect=False
    if argv[0]=='--collect':
        collect=True
        del argv[0]
    modes=""
    if argv[0]=='--refine':
        modes=argv[1]
        del argv[:2]
    target=None
    if argv[0]=='--target':
        target=F(argv[1])
        del argv[:2]
    for name in argv:
        round_profile(Path(name),pad,collect,modes,target)
