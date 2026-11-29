"""Three isolated stages: prepare (simulator), fit (blind), score (reveal)."""
import argparse, csv, hashlib, json, secrets
from pathlib import Path
import numpy as np
from design import predictors
from earth_motion import C_LIGHT, F_REF, SID, YEAR

N=360
CASES=[
  (2, 1, 0, 0), (20, .1, 0, 0), (20, 1, 0, 0),
  (20, 3, 0, 0), (20, 1, .005, 0), (20, 1, .01, 0),
  (20, 1, .02, 0), (20, 1, 0, .001), (20, 1, 0, .003),
  (20, 1, 0, .01), (20, 1, .005, .001)
]
# Values: differential drift RMS mHz, per-site white pilot noise mHz,
# signed common fractional pilot gain mismatch, signed half-difference gains.
def canonical(o):
    return json.dumps(o,sort_keys=True,separators=(',',':')).encode()

def digest(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def prepare(public,private,seed,reps):
    rng=np.random.default_rng(seed)
    t=SID*(np.arange(N)+rng.random(N))
    ba,bb,q=predictors(t)
    qnorm=q/np.sqrt(np.mean(q*q))
    dq=np.sin((2*np.pi/SID+2*np.pi/YEAR)*t)
    dq-=q*((dq@q)/(q@q))
    dq/=np.sqrt(np.mean(dq*dq))
    # Deliberately difficult common oscillation: 100 mHz RMS aligned
    # with the mass-sensitive template. It cancels in raw differences.
    common=.1*qnorm+.05*np.cos(2*np.pi*t/SID)
    truth=[]
    signals=[]
    for rms,sig,gcom,gdiff in CASES:
        for _ in range(reps):
            m=rng.uniform(.6,1.4)
            v=rng.uniform([-180,-180,-80],[180,180,80])
            ta=F_REF*m*np.sum((v-ba)**2,axis=1)/(2*C_LIGHT**2)
            tb=F_REF*m*np.sum((v-bb)**2,axis=1)/(2*C_LIGHT**2)
            sign=rng.choice([-1,1])
            a=rng.uniform(.8,1)
            d=sign*(rms/1000)*(a*qnorm+np.sqrt(1-a*a)*dq)
            # Unknown fixed and linear offsets specific to the science chains
            # remain even after correction, but are included in the fit.
            x=.03+.05*t/YEAR
            y=-.09-.08*t/YEAR
            u=common+d/2
            w=common-d/2
            sa=ta+u+x+rng.normal(0,.001,N)
            sb=tb+w+y+rng.normal(0,.001,N)
            ec=gcom*rng.choice([-1,1])
            ed=gdiff*rng.choice([-1,1])
            pa=(1+ec+ed)*u+rng.normal(0,sig/1000,N)
            pb=(1+ec-ed)*w+rng.normal(0,sig/1000,N)
            signals.append((sa,sb,pa,pb))
            truth.append([m,rms,sig,gcom,gdiff,ec,ed,sign,a])
    perm=rng.permutation(len(signals))
    Path(private).mkdir(parents=True,exist_ok=True)
    Path(public).mkdir(parents=True,exist_ok=True)
    p=Path(public)
    v=Path(private)
    np.savez(p/'anonymous-observations.npz',t=t,observations=np.array(signals)[perm])
    reveal={'seed':seed,'reps':reps,'truth':np.array(truth)[perm].tolist()}
    (v/'truth.json').write_bytes(canonical(reveal))
    (p/'commitment.json').write_bytes(canonical({'truth_sha256':digest(v/'truth.json'),
          'observations_sha256':digest(p/'anonymous-observations.npz'),'rows':len(truth)}))

def fit(public,pred):
    # No private folder, seed, case ID, true clock gains, or mass is an input.
    p=Path(public)
    c=json.loads((p/'commitment.json').read_bytes())
    assert digest(p/'anonymous-observations.npz')==c['observations_sha256']
    data=np.load(p/'anonymous-observations.npz')
    s=data['observations']
    _,_,q=predictors(data['t'])
    f=q/(q@q)
    d=s[:,0,:]-s[:,1,:]
    h=s[:,2,:]-s[:,3,:]
    preds={'observations_sha256':c['observations_sha256'],'truth_sha256':c['truth_sha256'],
           'method':['raw','unit-gain pilot subtraction'],
           'mass_ratio':np.column_stack((d@f,(d-h)@f)).tolist()}
    Path(pred).write_bytes(canonical(preds))
    print('Predictions frozen SHA256',digest(pred))

def score(public,private,pred,out,guard):
    p=Path(public)
    v=Path(private)
    pred_hash=digest(pred)
    if pred_hash!=guard:
        raise ValueError('Prediction file changed since the blinded fit')
    a=json.loads(Path(pred).read_bytes()); c=json.loads((p/'commitment.json').read_bytes())
    assert c['truth_sha256']==a['truth_sha256']==digest(v/'truth.json')
    assert c['observations_sha256']==a['observations_sha256']==digest(p/'anonymous-observations.npz')
    y=np.array(json.loads((v/'truth.json').read_bytes())['truth'])
    results=np.array(a['mass_ratio'])
    assert results.shape==(len(y),2)
    err=(results/y[:,[0]]-1)*100
    out=Path(out)
    with out.open('w') as f:
        w=csv.writer(f)
        w.writerow(['diff_drift_mHz_rms','pilot_mHz_per_site','common_gain_pct','half_gain_difference_pct',
          'raw_rmse_pct','pilot_rmse_pct','pilot_median_signed_pct',
          'pilot_pct_abs_within_1pct'])
        for rms,sig,gcom,gdiff in CASES:
            mask=np.all(y[:,1:5]==[rms,sig,gcom,gdiff],axis=1)
            r=err[mask]
            w.writerow([rms,sig,100*gcom,100*gdiff,*np.sqrt(np.mean(r*r,axis=0)),
              np.median(r[:,1]),100*np.mean(np.abs(r[:,1])<1)])
    print(out.read_text())

def main():
    p=argparse.ArgumentParser()
    sub=p.add_subparsers(dest='cmd',required=True)
    g=sub.add_parser('prepare'); g.add_argument('public'); g.add_argument('private')
    g.add_argument('--seed',type=int); g.add_argument('--reps',type=int,default=256)
    g=sub.add_parser('fit'); g.add_argument('public'); g.add_argument('pred')
    g=sub.add_parser('score')
    for s in ['public','private','pred','out','expected_prediction_sha']: g.add_argument(s)
    a=p.parse_args()
    if a.cmd=='prepare':
        prepare(a.public,a.private,a.seed if a.seed is not None else secrets.randbits(64),a.reps)
    elif a.cmd=='fit': fit(a.public,a.pred)
    else: score(a.public,a.private,a.pred,a.out,a.expected_prediction_sha)

if __name__=='__main__': main()
