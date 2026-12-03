# Equal-weight five-ray qutrit frames at three quarters

**Exact.** Every rank-one qutrit POVM with five effects of equal trace has projective-simulation visibility strictly above $7503/10000$. In particular every such frame is simulable at $3/4$. The construction supplies a simulation for the entire POVM, so it works simultaneously for every admissible cost. No irreducibility condition is used.

**Exact coverage.** In the five-ray shape coordinates, all five complement lengths are $2/5$. The full closed diagonal polygon is
$$
  0\le x,y\le 4/5,\qquad |x-y|\le 2/5\le x+y .
$$
This follows from closing the three triangles with sides $(2/5,2/5,x),(x,2/5,y),(y,2/5,2/5)$. Its area is $2/5$. All allowed folds at every point are covered, including collapsed triangles, endpoints and their limiting frames. The uncovered equal-weight set is empty. This slice has zero six-dimensional shape volume. The theorem here does not settle the remaining unequal-weight five-ray problem or the full N22 conjecture.

## Cloud run

**Float.** The full five-label solver started at $(x,y)=(0.40,0.40)$ on an NVIDIA RTX PRO 6000 Blackwell Server Edition. Across 144 pairs of fold angles, 1,200 Douglas–Rachford iterations gave estimated visibilities from 0.8439034834531397 to 0.8645305896928693. The maximum affine/cone iteration residual was 0.000004410648375946513. The solver used complex128 matrices and float64 real coordinates.

**Float proposals, exact acceptance.** The adaptive cover used the sufficient three-coordinate four-ray problem below. Its real frame representatives permit a float64 CUDA solver. Of the 649 distinct vertices, 631 produced an exactly acceptable record after 120 iterations and the other 18 after 480. The GPU run used zero CPU solver fallbacks. An independently generated Clarabel archive passed the same verifier. The finite certificate checks use integer and rational arithmetic throughout.

| Exact cover statistic | Result |
|---|---:|
| Closed leaves of side 1/64 | 417 |
| Closed leaves of side 1/32 | 51 |
| Total certified leaves | 468 |
| Distinct sorted vertices | 649 |
| Certified visibility on the required four-ray region | 167/200 |
| Uncovered equal-weight five-ray frames at 3/4 | 0 |

## Exact proof of the five-ray reduction

Write $E_j=cP_j$ with $c=3/5$, $P_j$ a unit-trace rank-one projector, and $\sum_j cP_j=I$. Depolarization is $D_v(M)=vM+(1-v)\operatorname{tr}(M)I/3$. Define
$$
 t_{ij}=\operatorname{tr}(P_iP_j),\quad L=1/c-1=2/3,\quad
 K_j=\sum_{i\ne j}t_{ij}P_i,\quad
 g=1/\sqrt{1-c}-1=\sqrt{10}/2-1 .
$$
Tightness gives $\sum_{j\ne i}t_{ij}=L$. Choose the deleted outcome $i$ uniformly. For $j\ne i$ set
$$
 B^{(i)}_j=c(I+gP_i)P_j(I+gP_i), \qquad B_i^{(i)}=0 .
$$
Since $I+gP_i=(I-cP_i)^{-1/2}$, the four surviving effects form a rank-one POVM, and each has trace $c+c^2t_{ij}/(1-c)\ge 3/5$. The cover proves their simulability at $b=167/200$. Rank-one compression gives $P_iP_jP_i=t_{ij}P_i$. Also $\sum_{i\ne j}P_i=I/c-P_j$. Therefore the uniform average $C$ satisfies
$$
 C_j/c=A P_j+kK_j,\qquad A=(4+2gL)/5,\qquad k=g^2/5 .
$$
In particular $A+kL=1$ and $\operatorname{tr}C_j=c$. By linearity and convexity $D_b(C)$ has a projective simulation.

For a second simulation, choose $i$ uniformly and perform the binary projective measurement with success projector $P_i$. Report $i$ on success. On failure report $j\ne i$ with probability $t_{ij}/L$. Its effects satisfy
$$
 H_j/c=P_j/3+I/3-K_j/2 .
$$
Mix $D_b(C)$ and $H$ in the ratio $1:2bk$. The two coefficients of $K_j$ cancel, and the result is exactly $D_v(E)$, with
$$
 v=\frac{bA+2bk/3}{1+2bk}>\frac{7503}{10000}>\frac34 .
$$
The verifier checks normalization, cancellation and both strict comparisons in $\mathbb{Q}(\sqrt{10})$. **Float rendering.** The achieved expression is approximately $0.7503599516$. This is a lower bound on the optimal visibility.

## Exact proof of the adaptive cover

**Four-ray chart.** The Gram matrix of a four-column qutrit isometry has form $I-zz^*$ for a unit vector $z$. Column phases and permutations put the coordinates in real nonnegative increasing order. The traces are $1-z_i^2$, so the family needed has $z_4^2\le2/5$. Write $s_i=z_i/(1+z_4)$, $R=\|s\|^2$, $D=1+R$. Then $z_{1:3}=2s/D$, $z_4=(1-R)/D$. Put $g_i=D e_i-2s_i s$ for the first three labels and $g_4=-2s$. The rows $g_i/D$ have exactly the desired Gram and give the desired POVM up to a common unitary. A direct multiplication also gives $\sum_i g_i g_i^T=D^2 I$. This proves the reduction for complex and degenerate frames as well.

The root is $[0,1/2]^3$. Ordering implies $2\max s_i+R\le1$. On each closed dyadic box the verifier rejects exterior boxes only when its coordinate endpoints preclude the ordering, this last inequality, or $(1-R)^2\le(2/5)(1+R)^2$ for $R<1$. Each subdivision exhausts its parent. Vertices can be sorted by simultaneously permuting coordinates and labels. The minimum-coordinate rule in cover.py gives monotone corner levels $w\in\{843/1000,85/100,86/100\}$. Consequently all corners of an accepted box support its common level.

**Corner certificates.** Each integer record describes a convex mixture of triples of positive real symmetric $3\times3$ matrices. Each slot has trace equal to its triple mass, and each triple sums to its mass times $I$. The verifier tests each slot by its exact leading principal minors, normalizes by total mass and assigns the three slots to the specified labels. A unit-trace ternary qutrit POVM with sum $I$ is projectively simulable. Indeed if one slot has rank one, the other two act on its orthogonal plane, sum to the plane identity and can be jointly diagonalized. If all three ranks are at least two, their supported traceless Hermitian perturbation spaces have total real dimension at least nine. Requiring their sum to vanish imposes at most eight constraints, so a nonzero perturbation in both directions excludes extremality. Compact convexity now gives the claim, including repeated labels by postprocessing.

For an arbitrary POVM the universal visibility $u=1/3$ has an explicit simulation. Spectrally refine it into rays with weights $a_l$. Choose ray $l$ with probability $a_l/3$, test its projector, and report its parent label on success. On failure draw label $j$ with probability $\operatorname{tr}(E_j)/3$. This gives $D_u(E)$ directly. At each vertex the verifier finds $0<\alpha<1$ for which all four effects $D_{1/u}(D_w(E_j)-\alpha M_j)$ are positive. Their sum is $(1-\alpha)I$. Hence the universal simulator supplies the residual exactly.

**Interpolation.** Let $s$ be any admissible point in an accepted box of side $h$. Independently sample each endpoint coordinate of $Y$ with mean $s_i$. Set $M_i=g_i(s)g_i(s)^T$, $\overline{M}_i=\mathbb{E}[g_i(Y)g_i(Y)^T]$, $S=\mathbb{E} D(Y)^2$. Weighting the vertex simulations by $D(Y)^2/S$ realizes $D_w(\overline{M}_i)/S$. Work at scale $D(s)^2$, choosing the unnormalized weight $(b/w)S$. Put $H_i=\overline{M}_i-M_i$, $\beta=b/u$, $a=\beta-b/w\ge0$. Applying inverse $D_u$ to the remaining effect yields
$$
 (1-b/w)\operatorname{tr}(M_i)I/3-\beta H_i+a\operatorname{tr}(H_i)I/3 .
$$
The sum is $[D(s)^2-(b/w)S]I$. Proving positivity simultaneously proves that the budget for the residual is available.

For the fourth label $H_4=4\operatorname{diag}(\operatorname{Var}Y_j)$, so $0\preceq H_4\preceq h^2I$ and $\operatorname{tr} M_4=4R$. For a main label let $e=h^2/2$. The shift in mean of $g_i$ is $\ell e_i$ where $\ell=\sum_j\operatorname{Var}Y_j-2\operatorname{Var}Y_i$ and $|\ell|\le e$. Thus $H_i$ is the cross term $\ell(g_i e_i^T+e_i g_i^T)$ plus the positive matrix $\ell^2 e_i e_i^T+\operatorname{Cov}(g_i(Y))$. Both the norm and absolute trace of the cross term are bounded by $2e(1+R_{hi})$. Independence bounds the total variance by the sum of expected one-coordinate conditional variances. In coordinate $i$ the derivative of $g_i$ is $-2Y$, and in coordinate $j\ne i$ it is $2Y_j e_i-2Y_i e_j$. If $m=\max_j(hi_j)^2$, the variance bound is $h^2(2R_{hi}+m)$. Finally every admissible effect has trace at least $3/5$, giving $\operatorname{tr}M_i\ge(3/5)(1+R_{lo})^2$. The two strict acceptance inequalities in cover.py apply these bounds to the displayed residual. They prove the claim at every point of each surviving closed box.

## Reproduction

The GPU archive SHA-256 is `5bad207a7703afab1cdf88ce2fefc313d2b36ff685640154e374c6b744807a2a`. The cloud and local replays matched. A second archive using independent CPU proposals is `verify_cpu.pyz` with SHA-256 `96f4403eb45970842ca6672c1b60906a7e064256572455a3280a17504d44715e`.

Run from the repository root. The portable checkers contain all required code and data.

```sh
proof_dir="$PWD/try/qutrit-five-equal-cover"
(cd /tmp && python3 -IS "$proof_dir/verify_equal_five.pyz")
(cd /tmp && python3 -IS "$proof_dir/verify_cpu.pyz")
for mutation in omit slot cancel overclaim; do
    (cd /tmp && python3 -IS "$proof_dir/verify_equal_five.pyz" "$mutation") && exit 1
done
```

The four deliberate errors remove a required corner, corrupt a positive slot, misweight the cancellation, and claim $0.751$. All four were rejected on the cloud GPU archive and again after downloading it.

To regenerate in a checkout with NumPy, SciPy, Clarabel and CUDA PyTorch, use a scratch folder so the shared proof archive is preserved. The same flat scratch layout was used by the cloud notebook.

```sh
proof_dir="$PWD/try/qutrit-five-equal-cover"
run_dir="$(mktemp -d)"
cp "$proof_dir"/*.py "$run_dir/"
cp try/qutrit-five-global-075/{cloud.py,case63.json} "$run_dir/"
cp try/qutrit-five-interpolation/{fit.py,chart.py} "$run_dir/"
cp try/qutrit-disproof-hunt/full_sdp.py "$run_dir/"
(cd "$run_dir" && python3 gpu_center.py && python3 gpu_cover.py && python3 bundle.py)
```

For independent CPU proposals, run `python3 propose.py` and then `python3 bundle.py` in a separate copy of the scratch directory. The Quadrillion workspace retains the GPU-generated files in `~/n22-equal-five-cover/`. The GPU was released after the standalone check.
