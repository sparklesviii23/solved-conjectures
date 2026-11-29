"""Solar-focused broad spectra at matched false-alarm rate. NumPy/SciPy."""
import csv
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.stats import binomtest

YR,SID,EC=365.256,.9972695663,.0167
C,F0,O=299792.458,1e8,29.7847
EPS=np.deg2rad(23.44)
gr=np.arange(-25.,161.,1.)
N=120
NOISE=5e-6
BASE=Path(__file__).parent
rng=np.random.default_rng(91321)
g=np.deg2rad(np.arange(0,360,7.5))
incoming=np.array([[v*np.cos(l)*np.cos(p),v*np.cos(l)*np.sin(p),v*np.sin(l)]
 for v in [115,190,270] for l in np.deg2rad([-30,25,55]) for p in g])
vv=np.linalg.norm(incoming,axis=1)
hh=incoming/vv[:,None]

def orb(M):
    E=np.array(M).copy()
    for _ in range(8): E-=(E-EC*np.sin(E)-M)/(1-EC*np.cos(E))
    R=1-EC*np.cos(E)
    e=np.stack([(np.cos(E)-EC)/R,np.sqrt(1-EC**2)*np.sin(E)/R,0*E],-1)
    o=O/np.sqrt(1-EC**2)*np.stack([-e[...,1],e[...,0]+EC,0*E],-1)
    return R,e,o

def focused(M):
    R,e,o=orb(M)
    A=4*O**2/(R[:,None]*vv**2*(1-e@hh.T))
    p=np.sqrt(1+A)
    velocities=[];weights=[]
    for sign in (1,-1):
        velocities.append(incoming+(vv/2*(1-sign*p))[...,None]*(e[:,None,:]-hh))
        weights.append((p+1/p+2*sign)/4)
    v=np.concatenate(velocities,axis=1)
    w=np.concatenate(weights,axis=1);w/=w.sum(1,keepdims=True)
    energy=np.sum(v*v,axis=-1)
    assert np.max(abs(energy-np.tile(vv**2,2)-2*O**2/R[:,None]))<1e-7
    return e,o,v,w

def spectrum(b,v,w):
    f=F0/(2*C**2)*np.sum((v-b[:,None,:])**2,axis=-1)
    x=(f-gr[0])/(gr[1]-gr[0])
    lo=np.floor(x).astype(int)
    assert lo.min()>5 and lo.max()<len(gr)-7
    arr=np.zeros((len(b),len(gr)))
    j=np.arange(len(b))[:,None]
    np.add.at(arr,(j,lo),w*(1-x+lo))
    np.add.at(arr,(j,lo+1),w*(x-lo))
    arr=gaussian_filter1d(arr,2,axis=-1,mode='constant',truncate=5)
    assert np.max(abs(arr.sum(1)-1))<1e-12
    assert np.max(abs(arr@gr-(w*f).sum(1)))<1e-11
    return arr

def translate(p,shift):
    z=np.arange(len(gr))[None,None,:]-shift[...,None]/(gr[1]-gr[0])
    i=np.floor(z).astype(int); w=z-i
    # End bins are zero in the chosen full-band scenarios.
    low=np.take_along_axis(p[None,:,:],np.clip(i,0,len(gr)-1),axis=-1)
    high=np.take_along_axis(p[None,:,:],np.clip(i+1,0,len(gr)-1),axis=-1)
    return (1-w)*low+w*high

def main():
    t=SID*(3*np.arange(N)+rng.random(N))
    M=2*np.pi*t/YR; psi=2*np.pi*t/SID
    e,o,v,w=focused(M)
    spin=.4651/np.sqrt(2)*np.stack([-np.sin(psi),np.cos(EPS)*np.cos(psi),np.sin(EPS)*np.cos(psi)],-1)
    pa,pb=[spectrum(o+sign*spin,v,w) for sign in (1,-1)]
    ca,cb=pa@gr,pb@gr
    mu=(v*w[...,None]).sum(1)
    assert np.max(abs(ca-cb-F0/C**2*((o-mu)*2*spin).sum(1)))<2e-12
    # Numerically check the exact symmetry extraction at reflected phases.
    e2,o2,v2,w2=focused(-M)
    mu2=(v2*w2[...,None]).sum(1)
    odd=(o-mu-(o2-mu2))/2
    assert np.max(abs(odd[:,0]+O*e[:,1]/np.sqrt(1-EC**2)))<1e-11
    assert np.max(abs(odd[:,2]))<1e-11
    X=np.stack([np.ones(N),(t-t.mean())/YR,np.cos(psi),np.sin(psi)],1)
    Q=np.linalg.qr(X)[0]
    proj=lambda x:x-(x@Q)@Q.T
    z1,z2=proj(ca),proj(ca-cb)
    z1w=z1/(z1@z1); z2w=z2/(z2@z2)
    ga=np.exp(.43*(gr-25)/70+.11*((gr-25)/70)**2)
    gb=np.exp(-.32*(gr-25)/70-.12*((gr-25)/70)**2)
    nuisance=np.sin(2*np.pi*(1/SID-1/YR)*t)
    c0=(ca.mean()+cb.mean())/2
    def spectrum_row(p,shift,g,cal,tilt):
        yy=translate(p,shift)
        response=np.exp(tilt[...,None]*(gr-25)/70)*g
        obs=yy*response+NOISE*rng.standard_normal(yy.shape)
        y=obs/g if cal else obs
        return y@gr/y.sum(-1)
    def sample(n,kind,cal=True,tilted=False,clean=False):
        batches=[]
        for start in range(0,n,32):
            m=min(32,n-start)
            # Test an explicit class of misidentifications: an instrumental broad
            # line with common additive drift partly along the single-site signal.
            shared=rng.uniform(-1.5,1.5,(m,1))*z1+ .05*np.cos(2*np.pi*t/YR+rng.uniform(0,2*np.pi,(m,1)))+.035*np.sin(psi)
            diff=.004*np.sin(2*np.pi*(1/SID-1/YR)*t+rng.uniform(0,2*np.pi,(m,1)))
            if clean: shared=np.zeros((m,N))
            signA,signB=shared+diff/2,shared-diff/2
            if kind=='null':
                signA,signB=signA+c0-ca,signB+c0-cb
            if kind=='exact mimic':
                # A non-astronomical line is given the exact physical shifts
                # by an unmonitored frequency systematic, yielding same powers.
                pass
            if tilted:
                ta=.002*np.cos(2*np.pi*t/YR+rng.uniform(0,2*np.pi,(m,1)))
                tb=.002*np.cos(2*np.pi*t/YR+rng.uniform(0,2*np.pi,(m,1)))
            else: ta=np.zeros((m,N));tb=ta
            A1=spectrum_row(pa,signA,ga,cal,ta)
            A2=spectrum_row(pa,signA,ga,cal,ta) # equal total spectra; same site drift
            B=spectrum_row(pb,signB,gb,cal,tb)
            batches.append(np.column_stack([((A1+A2)/2)@z1w,(A1-B)@z2w]))
        return np.concatenate(batches)
    def ci(x,n):
        return binomtest(x,n).proportion_ci(.95,method='wilson')
    # Independent calibration and evaluation nulls; threshold locked on each
    # chosen pipeline BEFORE evaluating power. Response stress uses nominal thresholds.
    rows=[]
    for mode,cal,clean in [('nominal corrected',True,False),('response not corrected',False,False),('no common drift',True,True)]:
        train=sample(2400,'null',cal,clean=clean)
        cut=np.sort(train,axis=0)[-25,:]
        for kind,stress in [('null',False),('candidate',False),('exact mimic',False),
                            ('null, response changing',True),('candidate, response changing',True)]:
            if (not cal or clean) and stress: continue
            vals=sample(1200,kind.split(',')[0],cal,stress,clean=clean)
            for i,pipe in enumerate(['single site, two spectra','two sites, one spectrum each']):
                nn=len(vals); nnpass=int((vals[:,i]>cut[i]).sum())
                lo,hi=ci(nnpass,nn)
                rows.append([mode,kind,pipe,nn,nnpass,100*nnpass/nn,100*lo,100*hi,float(cut[i]),np.median(vals[:,i])])
    with (BASE/'results.csv').open('w') as f:
        w=csv.writer(f);w.writerow(['mode','condition','pipeline','trials','pass','rate_pct','wilson_lo_pct','wilson_hi_pct','cut','median_score']);w.writerows(rows)
    with (BASE/'model-summary.txt').open('w') as f:
        p=np.average(np.sum(pa*(gr-ca[:,None])**2,axis=1)**.5)
        f.write(f'Azimuth-speed-latitude components at infinity: {len(incoming)}; local branches: {2*len(incoming)}\nMean site A spectral standard deviation: {p:.6g} Hz\nTemplate RMS A and pair: {np.sqrt(np.mean(z1*z1))*1000:.6g}, {np.sqrt(np.mean(z2*z2))*1000:.6g} mHz\n')
    print((BASE/'model-summary.txt').read_text());print((BASE/'results.csv').read_text())
if __name__=='__main__':main()
