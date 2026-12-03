"""Pin exact one-body laws and every representable disconnected product."""
import os,sys,json,subprocess,random
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal
root=Path(__file__).resolve().parent
sys.dont_write_bytecode=True
sys.path[:0]=[str(root),str(root.parent/'flag-sos-engine-v2')]
from model_v2 import canonical,moment_name
from model_v3 import build_model
from solve_v2 import solver_input
from verify_flag_sos_v2 import project_primal,check_primal,VerificationError

def sample(seed):
    rng=random.Random(seed)
    p=[rng.randint(5,15) for _ in range(9)];total=sum(p);p=[F(a,total) for a in p]
    s=[rng.randint(5,23) for _ in p];norm=sum(a*b for a,b in zip(p,s));s=[z/norm for z in s]
    g=[a*F(rng.randint(18,72),100) for a in s]
    return [{'p':a,'s':b,'g':c,'q':(b*b+c*c)/2} for a,b,c in zip(p,s,g)]

def av(law,kinds):
    from math import prod
    return sum(r['p']*prod(r[k] for k in kinds) for r in law)
def pbox(law):
    one=[3*av(law,['p']),av(law,['s','s']),av(law,['q']),3*av(law,['p','s'])]
    return tuple((x,x) for x in one)
def augment(model,law):
    eq=dict(model['equalities']);ids=model['bounds']
    stats=[0,0,0]
    for name,terms in model['monomials'].items():
        labels=set(i for t in terms for i in t[1:])
        rest=list(terms);factor=F(1)
        for i in labels:
            reach=[t for t in terms if i in t[1:]]
            if all(t[1:]==(i,) and t[0] in ('p','s','g','q') for t in reach):
                factor*=av(law,[t[0] for t in reach])
                for t in reach:rest.remove(t)
        if len(rest)==len(terms):continue
        other=moment_name(canonical(tuple(rest))) if rest else 'const'
        if other!='const' and other not in ids:
            stats[2]+=1;continue
        eq['single-law-'+name]={name:F(1),other:-factor}
        stats[bool(rest)]+=1
    return {**model,'equalities':eq},stats

def solve(v,mode,seed,law=None):
    law=sample(seed) if law is None else law;box=pbox(law)
    try:m=build_model(v,mode,box)
    except ValueError:return None
    m,stats=augment(m,law)
    env=dict(os.environ,VECLIB_MAXIMUM_THREADS='1',OPENBLAS_NUM_THREADS='1')
    io=subprocess.run(['/tmp/flag-sos-v3-pins-solver','--ipm'],input=solver_input(m,150,1e-10),
                       capture_output=True,text=True,env=env,check=True)
    rows=iter(io.stdout.splitlines());tag=next(rows).split();print(str(v),seed,tag,stats,flush=True)
    if tag[0]!='feasible':return None
    mom={name:Decimal(next(rows).split()[1]) for name in m['bounds']}
    try:
        cert=project_primal({'moments':mom},m,v,mode);check_primal(cert,m)
    except (VerificationError,AssertionError,KeyError,ValueError) as ex:
        print('projection failed',ex,flush=True)
        (root/'last_projection.json').write_text(json.dumps(dict(seed=seed,v=str(v),mode=mode,moments={k:str(x) for k,x in mom.items()})))
        return None
    obj=dict(format='flag-sos-v3-pinned-primal-1',v=str(v),mode=mode,box=[[str(a),str(b)] for a,b in box],certificate=cert)
    (root/f'law_pin_{mode}_{v.numerator}_{v.denominator}.json').write_text(json.dumps(obj))
    (root/f'one_body_law_{mode}_{v.numerator}_{v.denominator}.json').write_text(json.dumps([{k:str(x) for k,x in row.items()} for row in law]))
    return obj
if __name__=='__main__':
    v=F(sys.argv[1]);mode=sys.argv[2]
    for seed in range(int(sys.argv[3])):
        if solve(v,mode,seed):break
