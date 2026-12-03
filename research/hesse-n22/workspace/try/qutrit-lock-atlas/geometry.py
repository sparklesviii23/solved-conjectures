"""Weights refer to the stored cone witness. Metrics are defined in Methods.md."""
from atlas_io import *
from functools import lru_cache
from itertools import combinations, permutations
from scipy.spatial import ConvexHull
from scipy.optimize import minimize_scalar
sys.path[:0] = [str(ROOT.parent / "qutrit-partition-lemma/search")]
from partition_sdp import PARTITIONS, BASIS

def sic(t):
    w = np.exp(2j*np.pi/3)
    return np.array([np.roll([0, 1, -np.exp(1j*t)*w**j], k) for k in range(3) for j in range(3)])/np.sqrt(2)

@lru_cache(None)
def indices(n):
    return ([np.array(list(combinations(range(n), k))) for k in (2,3,4)],
            np.array(list(permutations(range(n),3))),
            np.array([[int(i in s) for i in range(n)] for k in range(n+1) for s in combinations(range(n),k)]))

def canonical(R, idx):
    """Anchor pair fixes the first two axes, third ray fixes residual phase."""
    a,b,c = R[idx].transpose(1,0,2)
    inner = lambda x,y: (x.conj()*y).sum(axis=-1)
    ab = inner(a,b)
    b = b*np.exp(-1j*np.angle(ab))[:,None]
    u = b-abs(ab)[:,None]*a
    norms = np.linalg.norm(u,axis=1)
    u /= np.maximum(norms,1e-15)[:,None]
    v = np.cross(a,u).conj()
    ac,vc = inner(a,c),inner(v,c)
    valid = (abs(ab)>1e-7)&(norms>1e-7)&(abs(ac)>1e-7)&(abs(vc)>1e-7)
    v *= np.exp(1j*np.angle(vc*ac.conj()))[:,None]
    axes = np.stack((a,u,v),axis=1)[valid]
    return R @ axes.conj().transpose(0,2,1)

def distance(R, idx):
    src = canonical(R, idx)
    # A reducible set can lack a connected triple. Reverse the roles and
    # register its orthocomplement through each nonparallel pair instead.
    if len(src)==0:
        A=[]
        for a,b in permutations(R,2):
            ab = np.vdot(a,b)
            if abs(ab)<1e-7: continue
            u=(b-ab*a)*np.exp(-1j*np.angle(ab))
            if np.linalg.norm(u)<1e-7: continue
            u/=np.linalg.norm(u)
            # All rays belong to this anchored plane or its orthogonal line.
            # The third axis phase therefore cancels in every projector.
            A.append(np.stack((a,u,np.cross(a,u).conj())))
        if not A:
            # Three mutually orthogonal directions and possible repetitions.
            A=[np.stack((a,b,np.cross(a,b).conj())) for a,b in permutations(R,2) if abs(np.vdot(a,b))<1e-7]
        src = R @ np.asarray(A).conj().transpose(0,2,1)
    def evaluate(t):
        ref=canonical(sic(t), np.array([[0,1,3]]))[0]
        ov=abs(src @ ref.conj().T)**2
        return float(np.sqrt(max(0,1-np.max((ov.max(1).mean(1)+ov.max(2).mean(1))/2))))
    grid=np.linspace(0,np.pi/9,7)
    vals=[evaluate(t) for t in grid]
    j=int(np.argmin(vals))
    opt=minimize_scalar(evaluate,bounds=(grid[max(0,j-1)],grid[min(6,j+1)]),method="bounded",options={"xatol":2e-7})
    return vals[0], min(vals[j],opt.fun)

def measure(R,c):
    n=len(c)
    (pairs,tri,quad), ordered, subsets=indices(n)
    g=R.conj()@R.T
    G=abs(g)**2
    P=R[:,:,None]*R[:,None,:].conj()
    X=np.einsum("nij,kji->nk",P,BASIS).real
    sv=np.linalg.svd(X,compute_uv=False)
    rank=np.linalg.matrix_rank(X,tol=1e-10)
    if rank==8:
        hull=ConvexHull(X)
        r=max(0.,float(min(-hull.equations[:,-1])))
        volume=hull.volume
    else:
        r=volume=0.
    ev=np.linalg.eigvalsh(G)
    prob=ev[ev>1e-12]/ev.sum()
    # For each sign choice, minimize a Hermitian Rayleigh quotient exactly.
    H=np.einsum("an,n,nij->aij",1-2*subsets,c,P)
    defect=float(np.min(subsets@c+np.linalg.eigvalsh(H)[:,0]))
    i,j=pairs.T
    amp=abs(g)
    red=amp>((np.sqrt(88)-1)/24)
    ids=tri.T
    a,b,d=ids
    barg=g[a,b]*g[b,d]*g[d,a]
    nonzero=abs(barg)>1e-12
    phase=np.angle(barg[nonzero])
    T=abs(np.linalg.det(R[tri]))**2
    redsub=np.all((subsets[:,i]*subsets[:,j])<=red[i,j],axis=1)
    maxamp=np.max(np.stack([amp[a,b],amp[b,d],amp[d,a]]),axis=0)
    h,f=distance(R,ordered)
    out=dict(inradius_K=r,vol8_K=volume,gram_det_XtX=(float(np.prod(sv**2)) if rank==n else 0.),kappa_K=(float(sv[0]/sv[7]) if rank==8 else None),rank_X=rank,
        gram_eig_min=ev[0],gram_eig_max=ev[-1],gram_rank_eff=sum(ev>1e-10),gram_spectral_entropy=-sum(prob*np.log(prob)),
        cone_weight_min=min(c),cone_weight_max=max(c), frame_potential_E=c@(G**2)@c-1.5,frame_potential_unweighted_excess=(G**2).sum()-13.5,polar_body_radius=1/r if r>1e-13 else None,
        dist_to_hesse_proj=h,dist_to_phased_sic=f,reducible_defect=max(0.,defect),x_min=min(G[i,j]),x_max=max(G[i,j]),x_std=G[i,j].std(),
        num_near_collisions=sum(G[i,j]>.90),num_near_collisions_097=sum(G[i,j]>.97),ramsey_red_edges=sum(red[i,j]),ramsey_blue_triangles=sum(maxamp<=(np.sqrt(88)-1)/24),
        ramsey_red_k4_count=sum(redsub & (subsets.sum(1)==4)),ramsey_red_omega=max(subsets.sum(1)[redsub]),min_triple_max_amp=min(maxamp),bargmann_abs_mean=abs(barg).mean(),bargmann_abs_std=abs(barg).std(),
        bargmann_phase_coherence=np.cos(3*phase).mean() if len(phase) else None,bargmann_near_real_fraction=np.mean(abs(np.sin(phase))<1e-3) if len(phase) else None,bargmann_phase_triples=int(sum(nonzero)),triple_det_min=min(T),triple_det_max=max(T),triple_det_zeros=sum(T<1e-4))
    if n==9:
        w=T[PARTITIONS].prod(1)
        prob=w[w>0]/w.sum() if w.sum()>1e-20 else []
        out.update(gurvits_Z1=w.sum(),gurvits_Z2=w@w,gurvits_H1=-sum(prob*np.log(prob)) if len(prob) else None)
    return out
