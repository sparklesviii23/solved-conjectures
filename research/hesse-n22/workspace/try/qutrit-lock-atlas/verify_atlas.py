"""Replay geometry, contact identities, visibility ordering and archived landmarks."""
from atlas_io import *
import argparse
import csv
from collections import Counter
from itertools import combinations
from math import factorial
from extract_atlas import meta
from fixed_effects import full, partition
from geometry import indices

def cmplx(a):
    u=np.asarray(a)
    return u[...,0]+1j*u[...,1]

def verify(require_all=True, replay=False):
    raw=list(frames())
    metadata=meta()
    rows=[json.loads(s) for s in (DATA/"atlas_50.jsonl").read_text().splitlines()]
    with (DATA/"atlas_50.csv").open() as stream:
        table=list(csv.DictReader(stream))
    checks=Counter(); maxima={}; failures=[]; missing=Counter()
    def check(name,ok,fid):
        checks[name]+=1
        if not ok: failures.append([name,fid])
    def near(name,a,b,tol,fid):
        error=float(np.max(np.abs(np.asarray(a)-b)))
        maxima[name]=max(error,maxima.get(name,0))
        check(name,np.isfinite(error) and error<=tol,fid)
    check("identical_id_sets",set(metadata)=={r["frame_id"] for r in rows}=={f for f,_,_ in raw},"all")
    check("unique_and_matching_lengths",len(raw)==len(rows)==len(table)==len(metadata),"all")
    for (fid,R,c),row,line in zip(raw,rows,table):
        check("matching_order",fid==row["frame_id"]==line["frame_id"],fid)
        check("csv_json_field_parity",all(line[k]==("" if v is None else str(v)) for k,v in row.items()),fid)
        n=len(R); G=abs(R.conj()@R.T)**2
        near("unit_rays",np.diag(G),np.ones(n),3e-10,fid)
        near("cone_identity",(R.T*c)@R.conj(),np.eye(3),1e-8,fid)
        check("positive_cone_weights",min(c)>0,fid)
        near("weight_sum",sum(c),3,1e-8,fid)
        P=R[:,:,None]*R[:,None,:].conj(); X=P-np.eye(3)/3
        pairs,tris,_=indices(n)[0]
        d=np.linalg.det((R.conj()@R.T)[tris[:,:,None],tris[:,None,:]]).real
        near("triple_det_max",row["triple_det_max"],max(d),4e-12,fid)
        near("triple_det_min",row["triple_det_min"],min(d),4e-12,fid)
        Z=np.einsum("n,nij,nkl->ikjl",c,P,P).reshape(9,9)
        near("frame_potential_tensor",np.trace(Z@Z).real-1.5,row["frame_potential_E"],1e-10,fid)
        if n==9:
            # Eight edge vectors, Frobenius inner products.
            Y=(X[1:]-X[0]).reshape(8,9)
            sv=np.linalg.svd(np.concatenate((Y.real,Y.imag),axis=1),compute_uv=False)
            near("simplex_volume",sv.prod()/factorial(8),row["vol8_K"],1e-12,fid)
            if row["rank_X"]==8:
                near("centered_polar_reciprocal",row["inradius_K"]*row["polar_body_radius"],1,1e-9,fid)
        K=R.conj()@R.T
        vals=G[pairs[:,0],pairs[:,1]]
        near("overlap_statistics",[vals.min(),vals.max(),vals.std()],[row["x_min"],row["x_max"],row["x_std"]],2e-13,fid)
        near("collision_counts",[sum(vals>.9),sum(vals>.97)],[row["num_near_collisions"],row["num_near_collisions_097"]],0,fid)
        threshold=(np.sqrt(88)-1)/24
        red=abs(K)>threshold
        counts={}
        for size in range(2,n+1):
            counts[size]=sum(all(red[i,j] for i,j in combinations(S,2)) for S in combinations(range(n),size))
        omega=max((k for k,v in counts.items() if v),default=1)
        near("ramsey_graph",[counts[2],counts[4],omega],[row["ramsey_red_edges"],row["ramsey_red_k4_count"],row["ramsey_red_omega"]],0,fid)
        blue=sum(all(not red[i,j] for i,j in combinations(S,2)) for S in tris)
        near("ramsey_blue_triangles",blue,row["ramsey_blue_triangles"],0,fid)
        spectrum=np.linalg.eigvalsh(G)
        near("gram_spectrum",spectrum[[0,-1]],[row["gram_eig_min"],row["gram_eig_max"]],1e-12,fid)
        i,j,k=tris.T
        delta=K[i,j]*K[j,k]*K[k,i]
        near("bargmann_moduli",[abs(delta).mean(),abs(delta).std()],[row["bargmann_abs_mean"],row["bargmann_abs_std"]],2e-13,fid)
        nz=abs(delta)>1e-12
        if nz.any():
            phase3=(delta[nz]/abs(delta[nz]))**3
            near("bargmann_phase",phase3.real.mean(),row["bargmann_phase_coherence"],1e-12,fid)
        if n==9:
            lookup={tuple(t):max(float(v),0) for t,v in zip(tris,d)}
            terms=[]
            for T,a0 in lookup.items():
                if 0 not in T: continue
                rem=sorted(set(range(9))-set(T))
                for t2 in combinations(rem[1:],2):
                    U=(rem[0],*t2)
                    V3=tuple(sorted(set(rem)-set(U)))
                    terms.append(a0*lookup[U]*lookup[V3])
            near("partition_normalizers",[sum(terms),np.dot(terms,terms)],[row["gurvits_Z1"],row["gurvits_Z2"]],2e-12,fid)
        if row.get("v_true") is None: missing["v_true"]+=1
        if row.get("v_leakage_unrestricted_hi") is not None:
            for k in ["v_true","v_gurvits_D1","v_best_3subset","v_best_4subset","v_120_polar_pair_relabel_lo","v_clock84_relabel_lo"]:
                if row.get(k) is not None:
                    check("unrestricted_dominates_"+k,row[k]<=row["v_leakage_unrestricted_hi"]+4e-5,fid)
        for a,b in [("v_120_zero_bias","v_120_polar_pair_relabel"),("v_polar84_intended","v_polar84_relabel"),("v_pair36_relabel","v_120_polar_pair_relabel"),("v_polar84_relabel","v_120_polar_pair_relabel")]:
            if row.get(a+"_lo") is not None and row.get(b+"_hi") is not None:
                check(a+"_nested_"+b,row[a+"_lo"]<=row[b+"_hi"]+3e-5,fid)
        if row.get("v_best_4subset_upper") is not None:
            check("nested_subsets",row["v_best_3subset"]<=row["v_best_4subset_upper"]+2e-5,fid)
        cert_path=DATA/"certificates"/(fid+".json")
        if not cert_path.exists():
            missing["contact_certificate"]+=1
            continue
        cert=json.loads(cert_path.read_text())
        if "effects" not in cert:
            missing["contact_effects"]+=1
            continue
        M=cmplx(cert["effects"]); V=cmplx(cert["perp"])
        near("effects_sum",sum(M),np.eye(3),1e-6,fid)
        near("perp_isometry",V.conj().transpose(0,2,1)@V,np.eye(2),1e-10,fid)
        near("perp_kernel",np.einsum("ni,nij->nj",R.conj(),V),0,1e-10,fid)
        mass=M.trace(axis1=1,axis2=2).real
        near("trace_masses",mass,cert["masses"],1e-10,fid)
        Q=V.conj().transpose(0,2,1)@M@V
        e=np.linalg.eigvalsh(Q)
        active=mass>1e-4
        s=np.array(cert["conditional_s"])[active].astype(float)
        b=np.array([np.linalg.norm(x) for x in cert["conditional_bias"] if x is not None])
        near("conditional_trace",s,e[active].sum(1)/mass[active],1e-9,fid)
        near("tangent_bloch_identity",s+b,2*e[active,1]/mass[active],1e-9,fid)
        check("positive_effects",np.linalg.eigvalsh(M).min()>=-1e-6,fid)
        if row.get("v_leakage_unrestricted_lo") is not None:
            # Validate unnormalized feasibility, including low-mass labels.
            residual=e[:,1]-(1-row["v_leakage_unrestricted_lo"])*mass/3
            check("contact_feasible_to_tolerance",max(residual)<3e-7,fid)
            maxima["contact_eigenvalue_violation"]=max(maxima.get("contact_eigenvalue_violation",0),max(residual))
        if "zero_bias_effects" in cert:
            from visibility import onb_libraries
            pol,_,_,pair,_,_=onb_libraries(R)
            lib=np.concatenate((pol,pair))
            ix=np.asarray(cert["zero_bias_assignment_columns"],int)
            amounts=np.asarray(cert["zero_bias_assignment_masses"])
            # The stored SOCP vector ends with its margin; only assignment columns contribute.
            use=ix<3*n*len(lib)
            ix,amounts=ix[use],amounts[use]
            ai,ci,li=np.unravel_index(ix,(len(lib),3,n))
            column=lib[ai,:,ci]
            fx=np.zeros_like(M)
            np.add.at(fx,li,amounts[:,None,None]*column[:,:,None]*column[:,None,:].conj())
            near("zero_bias_assignment",fx,cmplx(cert["zero_bias_effects"]),4e-7,fid)
            comp=V.conj().transpose(0,2,1)@fx@V
            near("zero_bias_isotropy",comp,comp.trace(axis1=1,axis2=2)[:,None,None]*np.eye(2)/2,4e-7,fid)
            if row.get("v_120_zero_bias_lo") is not None:
                zerr=np.linalg.eigvalsh(comp)[:,-1]-(1-row["v_120_zero_bias_lo"])*fx.trace(axis1=1,axis2=2).real/3
                check("zero_bias_visibility",max(zerr)<4e-7,fid)
        if "onb_matrices" in cert:
            U=cmplx(cert["onb_matrices"])
            labels=np.asarray(cert["onb_labels"])
            weights=np.asarray(cert["onb_weights"])
            near("onb_unitarity",U.conj().transpose(0,2,1)@U,np.eye(3),1e-7,fid)
            check("onb_positive_weights",weights.min()>=0,fid)
            reconstructed=np.zeros_like(M)
            for col in range(3):
                v=U[:,:,col]
                np.add.at(reconstructed,labels[:,col],weights[:,None,None]*v[:,:,None]*v[:,None,:].conj())
            near("onb_reconstruction",reconstructed,M,1.01e-6,fid)
        if "dual_costs" in cert:
            A=cmplx(cert["dual_costs"])
            near("dual_contact",np.einsum("nij,nj->ni",A,R),0,2e-8,fid)
            check("dual_psd",np.linalg.eigvalsh(A).min()>-1e-7,fid)
            near("dual_normalization",c@A.trace(axis1=1,axis2=2).real,3,5e-8,fid)
            if row.get("binary_max_surplus") is not None:
                m=A.trace(axis1=1,axis2=2).real
                v=row["dual_evaluation_visibility"]
                val=max((1-v)*(m[i]+2*m[j])/3-m[j]-np.linalg.eigvalsh(A[i]-A[j])[0]
                        for i in range(n) for j in range(n) if i!=j)
                near("binary_surplus",val,row["binary_max_surplus"],1e-10,fid)
    if replay:
        import subprocess
        subprocess.run([sys.executable,"-B",str(ROOT/"landmark_replay.py")],cwd=ROOT,check=True)
    for fid,R,c in raw:
        if fid in {"R01-000","R03-042","R03-024","R03-030"}:
            obj=next(x for x in rows if x["frame_id"]==fid)
            if fid in {"R01-000","R03-042"}:
                ref=(1+4*np.cos(np.pi/9))/6 if fid=="R01-000" else .79845220447136
                near("fixed_archived_landmark",full(R,c)["v_true"],ref,2e-6,fid)
            elif fid=="R03-024":
                near("gurvits_archived_first_power",obj["v_gurvits_D1_matrix"],.789922,3e-6,fid)
            else:
                near("gurvits_archived_squared_law",partition().solve(R,alpha=2)["v"],.623242,4e-6,fid)
    if require_all:
        check("all_contact_witnesses",not missing,"all")
        for stage in ("geometry","fixed","lock","sensitivity","subset"):
            expected={i for i,_,_ in raw}
            found={p.stem for p in (DATA/"rows"/stage).glob("*.json")}
            check("all_inputs_processed_"+stage,found==expected,"all")
        n8=json.loads((DATA/"n8_global_min_report.json").read_text())
        check("all_n8_starts",n8["completed_starts"]==n8["expected_starts"],"n8")
        landmarks=json.loads((DATA/"landmark_replay.json").read_text())
        check("archive_landmarks_passed",landmarks["passed"],"landmarks")
        report=json.loads((DATA/"empirical_report.json").read_text())
        check("all_envelope_rows",report["method"]["all_rows"]==len(raw),"reports")
        from verify_hesse_support import replay as hesse_witness
        check("rational_hesse_four_label_witness",hesse_witness()>0,"R01-000")
        sweep=json.loads((DATA/"zero_bias_075_sweep.json").read_text())
        check("independent_zero_bias_075_sweep",sweep["all_passed"] and sweep["feasible_count"]==len(raw) and sweep["minimum_visibility_replayed"]>=.75,"all")
    return dict(passed=not failures,counts=dict(checks),max_errors=maxima,missing=dict(missing),failures=failures)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--partial",action="store_true")
    p.add_argument("--replay-archives",action="store_true")
    args=p.parse_args()
    report=verify(not args.partial,args.replay_archives)
    dump(DATA/"verification.json",report)
    print(json.dumps(clean(report),indent=2))
    sys.exit(0 if report["passed"] else 1)
