# LYH01: two-port susceptibility, a finite-seam crossing criterion, and its limits
December 3, 2026. Restricted results, not a proof of Watanabe's Conjecture 1. No public post by this worker.

Notation as in the two-port scalar reduction LYG10. See https://arxiv.org/html/2612.02542v1, especially Theorem 2.10, Lemmas 2.12 and 3.10, and the monotonicity of the imaginary magnetization in couplings (Section 7). H is a connected m-sheet lift and N=|V(H)|. Choose distinct base vertices a,b, open C_eta by putting m−1 positively coupled edges from their fibers in H, and mark the remaining ports l,r. Explicitly one may number each of the two fibers independently, so ANY prescribed lift l of b and r of a can play b_0,a_(m−1); no spanning-tree gauge on H is required. Put s=tanh(eta). Write F=Z_C(it1), U_x=−∂_{y_x}Z_C(iy)|_{y=t1}, M_x=U_x/F; raw real spin correlation k=<sigma_l sigma_r>, and chi=∂_{y_r}M_l=k+M_l M_r. All first-region bounds below mean t before the first positive uniform-field zero of the graph being evaluated.

## 1. Exact discriminant and an adjacent-port lower bound
Let A be the 2-by-2 matrix of restricted partition functions by its two port spins, including port fields, and K=A(e^{eta sr})_{sr}. Spin flip gives real trace and determinant. The binary-table covariance identity implies det A=F² chi/4. The trace is cosh(eta) F(1+s k); det K=2 sinh(2eta) det A. Hence
  Delta/(cosh(eta)² F²)=(1+s k)²−4s chi.
Watanabe's cumulant positivity already gives chi>0 in the first region. For adjacent l,r with coupling J (or total direct coupling J), we have the explicitly magnetization-sensitive bound
  tanh(J)(1+M_l²) ≤ chi ≤ coth(J)(1+M_l²).
The same inequalities hold with l and r exchanged.

Proof: integrate all vertices except l,r with zero terminal fields, obtaining L exp(Keff sr+i p s+i q r), by Lemma 3.10. This is valid on the first region with positive terminal fields, because deleting the terminal fields increases the first radius. Keff>=J: remove the lr edge(s) first, integrate the remaining graph, then put the edges back; by edge and field monotonicity the cell's first region is inside the domain for the residual integration. If deleting all direct edges disconnects the terminals, the residual zero-field-terminal weights factor into one-terminal factors and Keff=J exactly. Otherwise Lemma 3.10 yields positive residual effective coupling. With Aangle=t+p, Bangle=t+q and tau=tanh(Keff), apply the two-spin formulas at this t. When varying the right field all integrated parameters remain fixed. Let x=tan(Aangle), y=tan(Bangle). Then
  M_l=(x+tau y)/(1−tau xy),
  chi=tau(1+x²)(1+y²)/(1−tau xy)²,
  chi/(1+M_l²)=tau(1+y²)/(1+tau² y²) in [tau,1/tau].
The formulas extend through removable tangent-coordinate singularities by continuity.

## 2. Non-asymptotic spectral-distance criterion with freely selectable ports
Set theta_*=min_e tanh J_e>0, and Q(s,theta)=sqrt((1+s)²/(4s theta)−1). If 0<t<t_H and
  max_x M_x^H(t) >= Q(s,theta_*),
there are adjacent ports, selected from the ORIGINAL H, such that the open-cell discriminant has a zero in (0,t]. It suffices that
  [cot(t_H−t)−cot(t_H+t)]/N >= Q(s,theta_*).
In particular these tests can be used at t=t_B if t_B<t_H; if t_B>=t_H there is always a crossing before t_H.

Proof: choose maximizing l and any neighbor r. Distinct projected vertices follow from looplessness. At t' within the cell first region, M_l^{C_eta}(t')>=M_l^H(t') by the coupling monotonicity of the imaginary magnetization. The raw k(t')<=k(0)<1 follows from the same signed-cumulant derivative argument as equation (3.7) of Lemma 3.10, applied with the independent extra port coupling increased from zero and with the ACTUAL field direction on ALL vertices; the proof of that particular inequality does not require the terminal fields to be zero, since it differentiates log F in the extra coupling. Thus as long as 1+s k has remained nonnegative, the discriminant ratio is <=(1+s)²−4s theta_*(1+M_l²), which is <=0 at the stipulated threshold. If 1+s k changes sign earlier, at its first zero the discriminant is already negative by chi>0. Delta(0)>0 by Perron and continuity finishes. If t_C<=t then M_l^{C_eta} diverges at its simple first zero, implying a discriminant crossing strictly earlier by the same reasoning. To get the spectral version, factor F_H(t)/F_H(0) into root-pair factors (1−sin²t/sin²theta) for 0<theta<pi/2 and possible cos(t) factors. Connected H with an edge has t_H<pi/2. Every factor contributes nonnegatively to −F'_H/F_H=sum M_x; the first pair contributes cot(t_H−t)−cot(t_H+t).

## 3. First-order local asymptotics and neighbor-residue Harnack estimate
Set T=t_H, p_x=U_x(T)/(−F'_H(T)). Simplicity, positivity and sum_x p_x=1 hold for a connected positive graph; alternatively each U_x(T)>0 follows from pinning and the simple aligned-field root together with the edge inequality below. For fixed graph, ports and seam labels as eta->0+,
  first zero of Delta = T−2 sqrt(eta p_l p_r)+O_H(eta).
At eta=0 the trace is F_H. At T, 4 det A_0(T)=U_l(T)U_r(T)>0, by the table identity in polynomial form 4 det A=F V_lr+U_l U_r, where V_lr is the unnormalized spin pair sum. Put z=sqrt(eta) and d=det A_0. Locally tr K−2 sqrt(det K)=F_H(t)−4 z sqrt(d(t))+O_H(z²), giving the stated simple Puiseux branches by the implicit function theorem. The lower branch is first by compact zero avoidance away from T, with the local branches separated by the simple nonzero slope.
For an edge xy with theta=tanh J, the identity U_y^H−theta U_x^H=sech(J) U_y^{H−e} follows from e^{J sigma_x sigma_y}=cosh J(1+theta sigma_x sigma_y). Before/at T the right side is nonnegative by edge monotonicity and first-region magnetization positivity (take the limit at T; disconnected deletion factors). Exchange x,y. Thus theta <= p_x/p_y <= 1/theta for adjacent vertices. Choosing a maximizer l and any adjacent r makes the coefficient >=2 sqrt(theta_*)/N. This local split by itself cannot bridge a fixed hypothetical positive gap t_H−t_G for arbitrarily small eta. The original LYG10 reduction made that limitation intrinsic.

## 4. Why one may not drop the other spectral poles
A tempting putative bound chi_lr(t)>=p_l p_r/(T−t)² throughout the common first region is false even with physical connected cover cells. Example: H=C6 (double cover of C3), all original tanh J=1/200; pick adjacent ports with distinct projections. At t=0 and eta=0, p_l=p_r=1/6 by symmetry. Then chi_lr(0)=[theta+theta^5]/[1+theta^6]<0.0051, whereas p_l p_r/T²>=1/(9 pi²)>0.011. The strict failure persists at small positive eta in the ACTUAL open cell C_eta by continuity of its simple first zero, its gradients and its zero-field correlation. Thus positivity of first-root residues does not supply a global first-pole-only lower bound, even though the exact divergence coefficient right at the root is p_l p_r. For fixed J and remote ports a homogeneous long cycle gives exponential suppression at t=0 against first-residue products 1/N².
