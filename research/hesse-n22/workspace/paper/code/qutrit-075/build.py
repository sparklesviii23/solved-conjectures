"""Build a self-contained replay of the strongest gap-free qutrit bounds."""
from fractions import Fraction as F
import json
from io import BytesIO
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

root=Path(__file__).resolve().parent
old=root.parent/'free-mass-cover'
base=old/'recovery/conditional-pair/verify_conditional_pair.pyz'
fixed_tails=[(F('0.71'),F(0),F('.352'),'archived/low'),(F('.71'),F('.625'),F(1),'archived/high')]
profiles={}
def add(kind, file):
    d=json.loads(file.read_bytes())
    if d.get('N',9)<9:return
    profiles[kind+'/'+file.name]=(F(d['v']),F(d['ml']),F(d['mh']),file)
for folder in (root/'transport/profiles').glob('*'):
    for kind in ('middle','upper'):
        for path in (folder/kind).glob('*.json'):add(kind,path)
for kind,folder in [('default','default/profiles'),('givens','pair/profiles'),('independent','independent/profiles'),('refit','transport/verified'),('refined','refined/verified'),('slope','transport/slope_verified')]:
    for path in (root/folder).glob('*.json'):add(kind,path)
ranges=fixed_tails+[(v,a,b,name) for name,(v,a,b,_) in profiles.items()]
def cover(v,pair_only=False):
    pos=F(0);chosen=[]
    while pos<1:
        options=[r for r in ranges if r[0]>=v and r[1]<=pos<r[2] and (not pair_only or not r[3].startswith("independent/"))]
        if not options:return None
        item=max(options,key=lambda r:r[2])
        chosen.append(item[3]);pos=item[2]
    return chosen
target,chosen=next((v,cover(v)) for v in sorted({r[0] for r in ranges},reverse=True) if cover(v))
pair_target,pair_chosen=next((v,cover(v,True)) for v in sorted({r[0] for r in ranges},reverse=True) if cover(v,True))
with ZipFile(base) as z,ZipFile(root/'verify_qutrit_075.pyz','w',ZIP_DEFLATED) as out:
    for name in ('pairs.py','conditional.py','star_base.py'):out.writestr(name,z.read(name))
    for name in ('Conditional-pair.md','Polar-pairs.md','Pair-cover.md'):out.writestr('notes/'+name,z.read(name))
    for name,where in [('upper.py','transport/upper.py'),('verify_default.py','default/verify_default.py'),('optimal.py','pair/optimal.py'),('pinching.py','independent/pinching.py'),('verify_independent.py','independent/verify_independent.py'),('verify_tail.py','tails/verify_tail.py'),('verify_mixed.py','tails/verify_mixed.py'),('verify_collision.py','tails/verify_collision.py'),('collision.json','tails/collision_closed.json'),('refined.py','refined/refined.py'),('slope.py','transport/slope.py')]:
        if (root/where).is_file():out.write(root/where,name)
    out.write(root/'run.py','__main__.py')
    out.write(root.parent/'directional-selection/Strict-counterexamples.md','notes/Contact-reduction.md')
    out.write(root.parent/'joint-certificates/qutrit-moments/Centered-stars.md','notes/Centered-stars.md')
    # Retain exactly the two unrestricted 0.71 tails used by this theorem.
    inner=BytesIO()
    with ZipFile(old/'ladder/normalized-polar/verify_cost_ratios.pyz') as prior, ZipFile(inner,'w',ZIP_DEFLATED) as trimmed:
        for name in prior.namelist():
            if name.startswith('profiles/n'):continue
            raw=prior.read(name)
            if name=='__main__.py':
                lines=raw.decode().splitlines()
                raw='\n'.join(line for line in lines if not (line.startswith('tail(') and ',9,' not in line or line.startswith('ranges(') and ',9,' not in line))+'\n'
            trimmed.writestr(name,raw)
    out.writestr('previous.pyz',inner.getvalue())
    if (root/'poles/verify_poles.pyz').is_file():out.write(root/'poles/verify_poles.pyz','poles.pyz')
    out.write(root/'independent/verify_fixture.pyz','fixture.pyz')
    for note in ['default/Distinguished-label.md','tails/Trace-dependent.md','transport/Trace-slopes.md','pair/Pair.md','independent/Independent.md']:
        out.write(root/note,'notes/'+Path(note).name)
    out.writestr('selected.json',json.dumps(chosen))
    out.writestr('pair-selected.json',json.dumps(pair_chosen))
    out.writestr('pair-target.json',json.dumps(str(pair_target)))
    for name in sorted(profiles):
        if name in chosen or name in pair_chosen or profiles[name][0]>=F(707,1000):
            out.write(profiles[name][3],name)
    out.writestr('target.json',json.dumps(str(target)))
print('Pair-only target',pair_target)
print('Target',target,'profiles',chosen)
