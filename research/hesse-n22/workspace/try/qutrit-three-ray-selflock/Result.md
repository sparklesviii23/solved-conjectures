# Three-ray self-locking and the surviving seven-ray region

**exact. The three-ray strategy leaves an open gap.** There is a strictly admissible seven-ray configuration where **every one of the 35 triples fails** at visibility $3/4$, even with a full ternary mixture on that triple. Its distance from each of the Hesse, two-trine and flag-plus-plane families exceeds **0.01**. Every frame within projector distance **0.000001** of this center remains admissible, still defeats every triple, and **does** lock at $3/4$ using a seven-label mixture of polar bases. This gives an explicit open piece of the missing region and a proof for that piece. The extent of the entire gap and N22 Statement 2 remain open. [Coordinates and certificates](survivor.json) · [Standalone check](verify_3ray.py)

## Three-ray thresholds

**exact.** For a triple, each outcome appears once in each ternary basis. Thus every effect has trace one. The full ternary SDP minimizes $t$ with $E_j\succeq0$, $\sum E_j=I$, $\operatorname{tr}E_j=1$, and $Q_j E_j Q_j\preceq t Q_j$. Visibility is $1-3t$. The anchored solver imposes the three anchored plane-block constraints before adding the effects. All conclusions about triple failure use this three-distinct-label convention. The four Gram parameters describe triples up to conjugation as well as unitary and ray phases. Conjugation preserves both optimizations. [Solver](triple.py)

| Rule | Status | Determinant cutoff | Least-eigenvalue cutoff | Condition-number cutoff |
|---|---|---:|---:|---:|
| Anchored | exact sufficient | $7/8$ | $4/5$ | $(\sqrt8+1)/(\sqrt8-1)$ |
| Full ternary | exact sufficient | $121/169$ | $3/(2+K)$ | $K=((\sqrt{12}+1)/(\sqrt{12}-1))^2$ |
| Anchored | float candidate for sharp cutoff | 0.72014264 | 0.65138782 | 2.60555128 |
| Full ternary | float candidate for sharp cutoff | 0.64128694 | 0.50248262 | 3.97035551 |

**float.** $K$ evaluates to **3.28209326**. Eight starts per objective in the four-dimensional search produced the displayed candidate extrema. None has a global optimality certificate. The exact boundary triples below establish equality within their respective slices. [Multistart outputs](optima.json) · [Independent slice bisections](boundaries.json)

**exact sufficient conditions.** Uniformly mix the six orders of Gram–Schmidt. Each permutation starts at its first ray and gives a permitted anchored basis. For a given label the first-position leakage vanishes. The other squared leakage norms are at most $1-D$ because the three squared Gram–Schmidt residual lengths are at most one and have product $D$. This gives the explicit plane split $X_i$ by averaging the two orders starting at $i$, assigning the appropriate column to its label. Each label leaks at most $2(1-D)/3$. If the least eigenvalue is $l$, trace three gives $D\ge l^2(3-2l)$ by concentrating the excess above $l$ in one eigenvalue. Alternatively the squared residual after projecting away both other rays is $1/(G^{-1})_{jj}$. Kantorovich applied to $G_{jj}=1$ bounds the squared leakage by $((\kappa-1)/(\kappa+1))^2$. Multiplication by $2/3$ gives the anchored condition-number cutoff.

**exact full bound.** For the polar basis apply the same Kantorovich angle inequality to the square root of the frame operator. Its condition number is $\sqrt\kappa$, giving the stated $K$. With extreme eigenvalues in ratio $k$, write the eigenvalues as a multiple of $(1,y,k)$. At fixed $k$, maximizing $27ky/(1+y+k)^3$ gives $y=(1+k)/2$ and $D\le4k/(1+k)^2$. Substitution of $K$ gives $121/169$. Also $k\le (3-2l)/l$. These are one-sided uniform guarantees.

### Boundary triples on the candidate slices

**exact anchored.** For all three candidate metrics the slice boundary is $(x,x,x,0)$ with $x=(5-\sqrt{13})/4$. Average any anchored strategy over the three-label permutations and conjugation, which preserve the leakage bound. The anchor masses become equal. In an anchor plane use the normalized sum and difference of the other two normalized projected rays. Interchanging those rays exchanges the two plane effects. Each effect therefore has diagonal $(1/2,1/2)$ and opposite real off-diagonals $\pm t/2$, $|t|\le1$. For a label, the two transverse leakages are
$$
[1-x+2x^2+t(2x-1)\sqrt{1+2x}]/6,\qquad
[1+x-t\sqrt{1+2x}]/6 .
$$
For $0<x<1/2$ both decrease with $t$. At $t=1$ the first reaches $1/12$ at the stated root and increases across it. The second is strictly below $1/12$ there.

**exact full least-eigenvalue and condition-number candidate slice.** For $(x,x,x,0)$ put $p=(1+2x)/3$. The rays have common squared axial component $p$ and their transverse directions form a real trine. Permutation averaging makes each effect diagonal on the transverse antisymmetric line with value $2/3-b$, and gives the axial and in-plane radial diagonals $1/3,b$. Their real coherence has absolute value at most $\sqrt{b/3}$. Thus leakage $\le1/12$ requires $b\ge7/12$ and transverse leakage at least $(\sqrt{pb}-\sqrt{(1-p)/3})^2$. Near the boundary this increases with $b$. Both requirements meet with equality at $b=7/12$ and maximal coherence, realizable by the symmetric ternary effects. The boundary is $x=(3p-1)/2$ for the root of $121p^2-94p+9=0$ in $(0.66,0.67)$.

**exact full determinant candidate slice.** Take $(x,0,0,0)$, where the phase is immaterial. Average over exchange of the pair, conjugation, and phase of the orthogonal third ray. In the normalized sum/difference basis of the pair, the third effect has diagonal entries $u,v\in[0,t]$. The pair effects each have plane diagonals $(1-u)/2,(1-v)/2$, opposite coherences, and axial diagonal $(u+v)/2$. At $t=1/12$ near the boundary the least possible leakage along the in-plane normal is $(\sqrt{(1+x)(1-v)}-\sqrt{(1-x)(1-u)})^2/4$, from maximal coherence. It is minimized at $u=0,v=t$, an admissible choice including the axial constraint. The boundary is the root of $529x^2-38x-167=0$ in $(0.59,0.60)$. [Exact scalar reductions and mutations](boundary.py)

## RTX PRO 6000 search and classification

**float.** The on-demand allocation failed for lack of capacity. A preemptible NVIDIA RTX PRO 6000 Blackwell Server Edition completed the scan and was released immediately. Each of three searches used the same 1,024 seeded starts and four sizes of independent mutations. Starts included Hesse, two trines, flag-plus-plane, their perturbations and fresh complex random rays. Every generated geometry had explicit nonnegative conditioning weights. Spectral clipping used $1.999999$ for conditioning, so this is an interior numerical search. It does not exhaust the equality surface. [GPU log](gpu.log) · [Coordinates, weights and scores](scan.npz)

| float quantity | Smallest observed |
|---|---:|
| Maximum squared triple volume, directly optimized on CUDA | 0.37500009375 |
| Maximum anchored visibility, SDP rescore | 0.42804913707 |
| Maximum full ternary visibility, SDP rescore | 0.61983192055 |

**float.** All three minima occurred at the slightly reconditioned Hesse seed. Geometry proposal and selection on CUDA used explicit feasible-basis lower bounds for the two visibility objectives, reaching **0.42804909** and **0.58625689** respectively. Independent CPU conic solves evaluated the actual objectives on potential survivors. Therefore these are minima among the recorded endpoints. A search that uses the optimized SDPs themselves at every GPU mutation remains outstanding. The CPU replay matched the GPU coordinates of all 3,072 endpoints rounded to seven decimals. Some endpoints repeat across objectives.

**float classification.** Of 3,072 endpoint records, **652** failed all anchored triples and **184** also failed all full ternary triples. By search stage the counts were respectively $(225,215,212)$ and $(70,57,57)$. The table of survivors gives every stage and row, best subthreshold visibility, and distance brackets to each family. A null full visibility denotes a successful full triple. Distances use the maximum projector norm over labels, minimized over common unitaries and permutations. Squared pair overlaps change by at most twice that distance. This gives lower bounds from Hesse's equal overlaps, the trines' equal cross overlaps, and the flag's two orthogonal pairs. Explicit alignments give upper bounds for Hesse and two trines. The flag upper bound of one is trivial. Of the 184 full survivors, **181** clear the Hesse and two-trine certified radii and also violate the near-flag overlap test by these lower bounds. The other three are the Hesse seed across the three objectives. Exact nearest-family distances and a classification of connected components across the continuous space remain undetermined. [Every survivor and distance brackets](distances.json) · [Conic classifications](classified.jsonl)

## Exact check on a new surviving family

**float discovery.** Broad-search row 49 had best anchored visibility **0.58492427** and best full visibility **0.69308108**. Its distance brackets were $[0.08934,0.13600]$ to Hesse, $[0.03460,0.67425]$ to two trines and $[0.08100,1]$ to flag-plus-plane, rounded for display. It arose from a Hesse perturbation, but lies outside the certified Hesse tube. The exact proof uses its rounded Gaussian-integer representative.

**exact triple obstruction.** For each triple, the verifier exhibits positive supported costs $Y_i$, scalars $b_i$ and a common Hermitian $A$ with $Y_i+b_iI\succ A$. Every ternary mixture then has loss at least $\operatorname{tr}A-\sum b_i$, strictly greater than $\sum\operatorname{tr}Y_i/12$. The verifier includes room to reproject the costs after perturbation and checks both sides of the conditioning sandwich. Different triples may have different separating costs, as required to exclude a self-locking triple.

**exact seven-label rescue.** On the same ball, a fixed list of triple probabilities mixes the polar bases of the moved rays. The checker approximates each polar basis by a rational matrix $B$. For matrix of columns $L$, positive $H\succeq hI$ and $V=\operatorname{polar}(B)$, polar optimality gives $\|\operatorname{polar}(L)-V\|_F\le2\|L-VH\|_F/h$ by comparing their real trace pairings with $L$. Also $\|V-B\|_F\le\|B^*B-I\|_F$. The checker uses rational upper bounds for both errors and for ray movement, then checks all seven leakage inequalities by rational positive pivots. The seven-label mixture covers every admissible cost, including costs selected after the geometry moves. No global bound on the remaining uncovered region follows from this local radius.

## Reproduction

From the experiment directory, with standard-library Python for the exact checks and NumPy, SciPy, Clarabel and CVXPY for numerical work. CUDA additionally needs PyTorch.

~~~sh
exp="$PWD"
(cd /tmp && python3 -IS "$exp/verify_3ray.py")
(cd /tmp && python3 -IS "$exp/verify_3ray.py" --mutations)
(cd /tmp && python3 -IS "$exp/boundary.py" --mutations)
# On the cloud RTX PRO 6000
OPENBLAS_NUM_THREADS=1 python3 -u scan.py
# On CPU, scan.py --cpu reproduces the endpoint arrays
OPENBLAS_NUM_THREADS=1 python3 -u scan.py --cpu
OPENBLAS_NUM_THREADS=1 python3 classify.py
OPENBLAS_NUM_THREADS=1 python3 distances.py
OPENBLAS_NUM_THREADS=1 python3 triple.py > boundaries.json
OPENBLAS_NUM_THREADS=1 python3 optimize.py
# Optional numerical refit; rewrites survivor.json in the current directory
OPENBLAS_NUM_THREADS=1 python3 fit.py
~~~
