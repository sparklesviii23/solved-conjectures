"""Prospective protocol-blind candidate test, synthetic frequency-centre arrays."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import secrets
import numpy as np
from scipy.stats import chi2
from forward import Model, N, SID, SOLAR, Y, S

PUBLIC_V = np.array([200/250,np.deg2rad(25),np.deg2rad(40)])
OTHER_V = np.array([100/250,np.deg2rad(110),np.deg2rad(6)])
SCI = .001
PILOT = .001
BAND = (.85, 1.15)
MISFIT_QUANTILE = .995
SCENARIOS = [
 ('candidate only', True, 'none', 0, 0),
 ('daily drift only', False, 'daily', 0, 0),
 ('candidate + daily drift', True, 'daily', 0, 0),
 ('matched drift only, tracked by pilot', False, 'matched', 0, 0),
 ('candidate + matched drift, nominal pilot', True, 'matched', 0, 0),
 ('matched drift only, modest mismatch', False, 'matched', .005, .001),
 ('candidate + matched drift, modest mismatch', True, 'matched', .005, .001),
 ('matched drift only, unmonitored', False, 'invisible', 0, 0),
 ('candidate + matched drift, unmonitored', True, 'invisible', 0, 0),
 ('pilot leakage alone, deliberately tuned', False, 'leak', 0, 0),
 ('same mass but different incoming stream', True, 'other', 0, 0),
]
METHODS=[('raw','standard',False),('pilot','standard',True),
         ('notch solar day','plus solar-day',False),('pilot + notch solar day','plus solar-day',True)]
def encode(x):
    return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def sha(file):
    return hashlib.sha256(Path(file).read_bytes()).hexdigest()
def rms(x):
    return np.sqrt(np.mean(x*x))
def prepare(pub,priv,seed,n,lock):
    rng=np.random.default_rng(seed)
    t=SID*(np.arange(N)+rng.random(N))
    model=Model(t,'standard')
    z=model.f(PUBLIC_V)
    wrong_stream=model.f(OTHER_V)
    zscale=rms(z)
    phase=S*t
    u0=.10*z/zscale+.05*np.sin(phase)
    a0=.37+.2*(t-t.mean())/365.256+.10*np.cos(phase)
    b0=-.19-.03*(t-t.mean())/365.256-.14*np.sin(phase)
    samples=[]; labels=[]
    present_controls=np.zeros((0,N))
    for label,signal,mode,gm,gh in SCENARIOS:
        zsignal=(wrong_stream if mode=='other' else z) if signal else np.zeros(N)
        drift = np.zeros((n,N)); unseen = np.zeros_like(drift)
        common=np.broadcast_to(u0,(n,N))
        g1=np.broadcast_to(gm+gh,(n,1))
        g2=np.broadcast_to(gm-gh,(n,1))
        if mode=='daily':
            phi=rng.uniform(0,2*np.pi,(n,1))
            theta=rng.uniform(0,2*np.pi,(n,1))
            drift=.020*np.cos(SOLAR*t+phi)*(1+.10*np.cos(2*Y*t+theta))
        if mode=='matched':
            drift=np.tile(z,(n,1))
        if mode=='invisible':
            unseen=np.tile(z,(n,1))
        if mode=='leak':
            common=-.10*np.broadcast_to(z/zscale,(n,N))
            g1=np.full((n,1),zscale/.20)
            g2=-g1
        sa=a0+zsignal/2+common+drift/2+unseen/2+rng.normal(0,SCI,(n,N))
        sb=b0-zsignal/2+common-drift/2-unseen/2+rng.normal(0,SCI,(n,N))
        pa=(1+g1)*(common+drift/2)+rng.normal(0,PILOT,(n,N))
        pb=(1+g2)*(common-drift/2)+rng.normal(0,PILOT,(n,N))
        samples.append(np.stack([sa,sb,pa,pb],1))
        labels.extend([label]*n)
    # Exact indistinguishability at the distribution level: blind to
    # signal vs an identical science-only differential drift, with equal pilots.
    fake=z
    assert np.array_equal(a0+z/2+u0,a0+u0+fake/2) or np.allclose(a0+z/2+u0,a0+u0+fake/2,atol=1e-15,rtol=0)
    perm=rng.permutation(len(labels))
    pub=Path(pub); priv=Path(priv)
    pub.mkdir(parents=True,exist_ok=True);priv.mkdir(parents=True,exist_ok=True)
    np.savez(pub/'observations.npz',t=t,data=np.concatenate(samples)[perm])
    truth={'seed':seed,'n':n,'labels':np.array(labels)[perm].tolist()}
    (priv/'truth.json').write_bytes(encode(truth))
    c={'observations':sha(pub/'observations.npz'),'truth':sha(priv/'truth.json'),
       'rule':Path(lock).read_text().strip(),'rows':len(labels)}
    (pub/'commitment.json').write_bytes(encode(c))

def fit(pub,out):
    pub=Path(pub)
    c=json.loads((pub/'commitment.json').read_bytes())
    assert sha(pub/'observations.npz')==c['observations']
    assert sha(__file__)+':'+sha(Path(__file__).with_name('forward.py'))==c['rule']
    obs=np.load(pub/'observations.npz')
    t,data=obs['t'],obs['data']
    raw=data[:,0]-data[:,1]
    pilot=data[:,2]-data[:,3]
    decisions=[]
    for name,base,corrected in METHODS:
        md=Model(t,base)
        z=md.f(PUBLIC_V)
        d=md.project(raw-pilot if corrected else raw)
        sig=np.sqrt(2*SCI**2+(2*PILOT**2 if corrected else 0))
        q=np.linalg.norm(z)
        a=d@z/q**2
        err=d-a[:,None]*z
        residual=np.sum(err*err,axis=1)/sig**2
        df=N-md.Q.shape[1]-1
        keep=(a>=BAND[0])&(a<=BAND[1])&(a*q/sig>=3)&(residual<=chi2.ppf(MISFIT_QUANTILE,df))
        decisions.append(dict(name=name,decision=keep.astype(int).tolist(),amplitude=a.tolist(),norm_mHz=1000*rms(z)))
    Path(out).write_bytes(encode(dict(commitment=c,results=decisions)))
    print(sha(out))

def score(pub,priv,preds,guard,out):
    pub=Path(pub); priv=Path(priv)
    assert sha(preds)==Path(guard).read_text().strip()
    c=json.loads((pub/'commitment.json').read_bytes())
    assert sha(priv/'truth.json')==c['truth']
    fit_result=json.loads(Path(preds).read_bytes())
    assert c==fit_result['commitment']
    labels=np.array(json.loads((priv/'truth.json').read_bytes())['labels'])
    with Path(out).open('w') as f:
        w=csv.writer(f)
        w.writerow(['scenario','method','candidate_or_same_mass_alternate_present','n','accepted',
                    'acceptance_pct','wilson95_low_pct','wilson95_high_pct','median_amplitude','template_rms_mHz'])
        for label,signal,_,_,_ in SCENARIOS:
            ix=labels==label
            for r in fit_result['results']:
                n=int(ix.sum()); k=int(np.asarray(r['decision'])[ix].sum())
                p=k/n; z=1.959963984540054; den=1+z*z/n
                mid=(p+z*z/(2*n))/den
                rad=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
                w.writerow([label,r['name'],signal,n,k,100*p,100*max(0,mid-rad),
                            100*min(1,mid+rad),np.median(np.asarray(r['amplitude'])[ix]),r['norm_mHz']])

def main():
    p=argparse.ArgumentParser()
    sub=p.add_subparsers(dest='cmd',required=True)
    a=sub.add_parser('prepare')
    for key in ['pub','priv','lock']: a.add_argument(key)
    a.add_argument('--seed',type=int); a.add_argument('--n',type=int,default=1000)
    a=sub.add_parser('fit')
    for key in ['pub','out']: a.add_argument(key)
    a=sub.add_parser('score')
    for key in ['pub','priv','preds','guard','out']: a.add_argument(key)
    a=p.parse_args()
    if a.cmd=='prepare': prepare(a.pub,a.priv,a.seed if a.seed is not None else secrets.randbits(64),a.n,a.lock)
    elif a.cmd=='fit': fit(a.pub,a.out)
    elif a.cmd=='score': score(a.pub,a.priv,a.preds,a.guard,a.out)

if __name__=='__main__': main()
