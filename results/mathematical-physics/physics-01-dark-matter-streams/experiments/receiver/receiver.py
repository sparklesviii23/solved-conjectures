"""Synthetic dual-tone complex ADC and blinded candidate test. NumPy/SciPy."""
from pathlib import Path
import csv, hashlib, json, secrets, sys
import numpy as np
from scipy.signal import firwin, upfirdn
from scipy.stats import chi2
from forward import Model, N, SID
F=np.array([-3.,3.])
FS=16
T=np.arange(256)/FS
TDEC=np.arange(17)*.5
CENTER=TDEC-TDEC.mean()
H=firwin(49,1.2,fs=FS)
DEMOD=np.exp(-2j*np.pi*F[:,None]*T)
GAIN=np.array([1.,.6])
SIG_NOISE=.32
V=np.array([.8,np.deg2rad(25),np.deg2rad(40)])
P=Path(__file__).parent
SCENES=('clean candidate','daily drift only','candidate + daily drift','tracked fake',
        'candidate + tracked fake','pilot-blind fake','candidate + pilot-blind fake',
        'gain-leakage fake')
REPS=60

def hashbytes(b): return hashlib.sha256(b).hexdigest()
def regularize(x): return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def adc(x): return np.rint(np.clip(x,-3.5,3.5)/3.5*2047)/2047*3.5

def synth(offsets, rng):
    # at each of two receivers, science and pilot are summed before digitizing
    shape=offsets.shape[:-1]
    ph=rng.uniform(0,2*np.pi,offsets.shape)
    amplitude=GAIN*rng.uniform(.88,1.12,offsets.shape)
    angles=2*np.pi*(F+offsets)[...,None]*T+ph[...,None]
    x=np.sum(amplitude[...,None]*np.exp(1j*angles),axis=-2)
    x+=SIG_NOISE/np.sqrt(2)*(rng.standard_normal(x.shape)+1j*rng.standard_normal(x.shape))
    return adc(x.real).astype(np.float32)+1j*adc(x.imag).astype(np.float32)

def receiver(iq):
    low=upfirdn(H,iq[...,None,:]*DEMOD,down=8,axis=-1)[...,7:24]
    ph=np.unwrap(np.angle(low),axis=-1)
    return ph@CENTER/(2*np.pi*(CENTER@CENTER))

def projected_fit(centres,md,q,noise_cov):
    # independent noise calibration on controlled dual-tone recordings
    d=centres[:,0]-centres[:,1]
    sa=d[:,0]; pa=d[:,1]
    ans=[]
    for i,vec in enumerate([sa,sa-pa]):
        y=md.project(vec)
        a=float(y@q/(q@q))
        s=np.sqrt(2*noise_cov[i])
        r=float(np.sum((y-a*q)**2)/s**2)
        ok=.85<=a<=1.15 and a*np.linalg.norm(q)/s>=3 and r<=chi2.ppf(.995,N-md.Q.shape[1]-1)
        ans.append((a,r,bool(ok)))
    return ans

def one_scene(i, z, t, rng):
    w=2*np.pi/SID
    common=.1*z/np.sqrt(np.mean(z*z))+.035*np.sin(w*t)
    sig=i in (0,2,4,6)
    d=np.zeros(N)
    unseen=np.zeros(N)
    if i in (1,2):
        d=.02*np.cos(2*np.pi*t/365.256*(365.256/SID-1)+rng.uniform(0,2*np.pi))*(1+.1*np.cos(4*np.pi*t/365.256+rng.uniform(0,2*np.pi)))
    if i in (3,4): d=z
    if i in (5,6): unseen=z
    if i==7: common=-.1*z/np.sqrt(np.mean(z*z))
    g=np.sqrt(np.mean(z*z))/.2 if i==7 else 0.
    off=np.zeros((N,2,2))
    off[:,0,0]=common+(sig*z+d+unseen)/2
    off[:,1,0]=common-(sig*z+d+unseen)/2
    off[:,0,1]=(1+g)*(common+d/2)
    off[:,1,1]=(1-g)*(common-d/2)
    return off

def main(seed):
    rng=np.random.default_rng(seed)
    # Hold-out calibration waveforms with known frequencies, not candidate runs.
    off=rng.uniform(-.16,.16,(12000,2))
    err=receiver(synth(off,rng))-off
    cov=[np.mean(err[:,0]**2),np.mean((err[:,0]-err[:,1])**2)]
    theory=dict(known_calibration_waveforms=12000,
          science_rmse_mHz=1000*np.sqrt(cov[0]),pilot_rmse_mHz=1000*np.sqrt(np.mean(err[:,1]**2)),
          corrected_rmse_mHz=1000*np.sqrt(cov[1]))
    t=SID*(np.arange(N)+rng.random(N))
    md=Model(t,'standard')
    q=md.f(V)
    # Freeze acquisition and decision code and labels before any challenge data.
    trials=rng.permutation(np.repeat(np.arange(len(SCENES)),REPS))
    commitment={'rule':hashbytes(Path(__file__).read_bytes()),
                'forward':hashbytes(P.joinpath('forward.py').read_bytes()),
                'truth':hashbytes(regularize(trials.tolist())), 'records':len(trials)}
    P.joinpath('commitment.json').write_bytes(regularize(commitment))
    # Freeze raw-demodulated measurements before invoking the blind decision function.
    raw_digest=hashlib.sha256()
    centres=[]
    for idx in trials:
        iq=synth(one_scene(idx,q,t,rng),rng)
        raw_digest.update(iq.tobytes())
        centres.append(receiver(iq))
    decisions=[projected_fit(r,md,q,cov) for r in centres]  # no labels passed to fit
    bundle=regularize(decisions)
    P.joinpath('run-digests.json').write_bytes(regularize({'adc_stream_sha256':raw_digest.hexdigest(),
              'decisions_sha256':hashbytes(bundle)}))
    assert hashbytes(regularize(trials.tolist()))==commitment['truth']
    a=np.array(json.loads(bundle))
    with P.joinpath('results.csv').open('w') as f:
        w=csv.writer(f)
        w.writerow(['condition','n','accepted_raw','accepted_pilot','median_amplitude_raw','median_amplitude_pilot'])
        for i,k in enumerate(SCENES):
            x=a[trials==i]
            w.writerow([k,len(x),*x[:,:,2].sum(axis=0).astype(int),*np.median(x[:,:,0],axis=0)])
    P.joinpath('calibration.json').write_bytes(regularize(theory))
    P.joinpath('seed.txt').write_text(str(seed)+'\n')
    print(theory)
    print(P.joinpath('results.csv').read_text())

if __name__=='__main__':
    main(int(sys.argv[1]) if len(sys.argv)>1 else secrets.randbits(64))
