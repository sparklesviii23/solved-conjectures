# The seven-ray lock at three quarters

**Exact verdict.** Statement 1 holds at the inclusive conditioning cutoff 2. Statement 2 remains open. The universal N22 target $v_3\ge 3/4$ also remains open.

**Exact progress.** On every seven-ray geometry allowed by Statement 2, we prove the required inequality for equal isotropic costs, with visibility up to **0.7501**. The proof also covers a quantified range of unequal, anisotropic costs at **0.75**. For **every** admissible cost, we determine the sharp unrestricted lock for all 36 seven-ray Hesse subsets. It is
$$
v_H=\frac{1+4\cos(\pi/9)}6,\qquad 0.7931284<v_H<0.7931285.
$$
We also certify a specific admissible set where every assignment on the 56 polar and pair bases loses at $3/4$, a single cost-dependent two-column rotation wins against the separating cost, and the unrestricted lock reaches at least **0.79** for every cost.

**Float search.** The smallest unrestricted visibility found on 426 configurations was **0.793128395**, at Hesse within solver resolution, a margin of about **0.0431284**. Two cloud RTX PRO 6000 runs also tested adversarial costs and adapted the bases to them. Both outputs were copied, checksummed and independently analyzed. Both GPU allocations were released.

**Plain English.** Conditioning guarantees that some three rays collectively line up well with the three directions of an orthonormal basis. That controls the total error when every direction costs the same. In the full problem each label can assign its own price to each of two perpendicular directions. An adversary can place a high price precisely where a fixed basis makes its error. On the hardest symmetric example we can mix 22 bases so these directional errors balance exactly. The missing step is a rule that guarantees enough balance or enough improvement from rotating the basis on **every** admissible geometry.

**Five-ray handoff, exact.** The five-ray campaign proved visibility at least 0.75003 for every cost and geometry with all five traces in [0.58, 0.62], and at least 3/4 throughout [0.57992, 0.62008]. Outside those bands it exhibited an open patch where its particular deletion and repair construction exceeds the noise budget. The general five-ray theorem remains open. The present effort proceeds through the independent seven-ray reduction. [Five-ray map](../qutrit-five-complete-map/Result.md)

## The statement and its implication

**Exact formulation.** For unit representatives $q_i\in\mathbb C^3$, write $P_i=q_iq_i^*$, $K_i=I-P_i$, and $S(w)=\sum_{i=1}^7 w_iP_i$. Normalize $\sum w_i=1$. Admissibility means **there exists** $w_i\ge0$ with $S(w)>0$ and $\lambda_{\max}(S(w))\le2\lambda_{\min}(S(w))$, or $\kappa^*(Q)\le2$. The seven rays need not sum to a measurement under any weights. For **every** such $Q$, and **every** tuple of Hermitian costs $Y_i=K_iY_iK_i\succeq0$, normalized by $\sum_i s_i=1$, $s_i=\operatorname{tr}Y_i$, Statement 2 asks for **some** orthonormal basis $u_1,u_2,u_3$ and labels $\ell_1,\ell_2,\ell_3\in\{1,\ldots,7\}$ such that
$$
 \Phi=\sum_{a=1}^3\left[s_{\ell_a}/12-u_a^*Y_{\ell_a}u_a\right]\ge0 .
$$
Labels may repeat. The all-zero cost gives equality without normalization. Basis and labels may depend on the costs. Equivalently, for each $Q$ there is a **single mixture** of labelled bases, with effects $N_i$, satisfying $K_iN_iK_i\preceq\operatorname{tr}(N_i)K_i/12$ simultaneously for every label. This follows by minimax for the two compact convex strategies. A zero-mass label is allowed. At visibility $v$, replace $1/12$ by $\tau=(1-v)/3$. [Lock definitions](../qutrit-dual-game-k7/Result.md) · [Universal dual reduction](../qutrit-three-quarters-nullstellensatz/System.md)

**Exact conditional implication to N22.** If a finite qutrit measurement fails projective simulation at $v=3/4$, separate its depolarization from the compact convex simulator set. Optimize the separating linear functional over measurements and take an extreme optimizer. The dual gives complementary costs $Y_i\succeq0$ vanishing on the ranges of its effects; every labelled basis has strictly negative payoff after the common affine shift in the cited reduction. For an extreme optimizer $\sum_i\operatorname{rank}(E_i)^2\le9$, by the dimension of independent supported Hermitian perturbations. Spectrally split the nonzero effects to obtain at most nine rank-one effects, duplicating the respective cost. Any assignment on the refined labels pushes down to an assignment on the originals with identical payoff. Pad to nine by splitting an existing positive effect into proportional copies, retaining its ray and cost. Statement 1 produces two effects with sum at most $I/2$. The retained seven have **inherited** positive frame operator between $I/2$ and $I$. Renormalize their weights and, if necessary, rescale their costs. If all seven costs vanish, every basis using them already has zero score. Statement 2 would otherwise give a nonnegative basis payoff on those seven. Both possibilities contradict separation.

This argument permits repeated rays. If proving a result first for distinct rays, perturb them slightly while preserving a conditioning witness even at equality. For the perturbed $S_\epsilon=\sum w_i P_{i,\epsilon}$, apply $S^{1/2}S_\epsilon^{-1/2}$ to every representative. Renormalize vectors, absorb the squared lengths into the weights and then apply one common weight normalization. The frame operator stays proportional to $S$. The invertible map preserves distinctness, including zero-weight perturbed rays. Compactness of the mixtures gives the weak inequalities in the limit. Classical outcome merging and convex mixing preserve simulability and commute with depolarization. This is a universal separation argument. A lock on one contact frame alone need not simulate the original measurement on that frame. [Statement 1](../qutrit-dstar-and-k7/Result.md) · [Isolated replay](statement1.log)

## Exact uniform result for all admissible geometries

Let $f=12501/5000=2.5002$. There is a nonsingular triple $T$ whose polar basis has
$$
 \sum_{i\in T} |\langle q_i,u_i\rangle|^2>f.
$$
The following proof works for arbitrary complex phases, repeated rays, zero weights and $\kappa^*=2$.

1. Choose any normalized witness $w$. The sorted eigenvalue simplex of $S$ has vertices $(1/3,1/3,1/3),(1/4,1/4,1/2),(1/5,2/5,2/5)$. Concavity of $e_2(S)=(1-\operatorname{tr}S^2)/2$ and of $\log\det S$ gives $e_2(S)\ge5/16,\ \det S\ge1/32$. Its spectral width is at most $1/4$, and $w_i\le\lambda_{\max}(S)\le1/2$.
2. Let $G_T$ be the Gram matrix of a triple of unit columns, $D_T=\det G_T$, $u=\operatorname{tr}\sqrt{G_T}$. The desired fidelity sum is at least $u^2/3$, by Cauchy–Schwarz on the polar diagonal. A triple with $D_T\ge D_0=27/80$ suffices. To see this, fix the sum $u$ and squared sum 3 of its three singular values. Their largest product occurs with the two smaller singular values equal. An interior extremum has two equal by Lagrange multipliers, and the centered triple product is larger for two smaller equal entries than for two larger equal entries. At a zero entry the product vanishes. For the maximizing pattern $(x,x,\sqrt{3-2x^2})$, both sum and product increase on $0\le x\le1$. At $x=6243/10000$, the sum already exceeds $\sqrt{3f}$ while the squared product is still below $D_0$.
3. Suppose all $D_T<D_0$. Put $t=\sqrt{3f}$, $p=(t^2-3)/2$, $C=471/50$. We have $2t\sqrt{D_T}\ge C D_T$. It suffices to find a triple with $e_2(G_T)+C D_T>p^2$. Indeed $((u^2-3)/2)^2=e_2(G_T)+2u\sqrt{D_T}$. As a function of $u\ge\sqrt3$, the left side minus $2u\sqrt D$ is strictly convex, starts nonpositive and crosses the positive level $e_2(G_T)$ once. A singular triple cannot satisfy the sufficient inequality, since $e_2(G_T)\le9/4<p^2$ when the rank is at most two.
4. Write $w_T=\prod_{i\in T}w_i,\ d=\sum_i(w_i-1/7)^2,\ D_3=\sum_i(w_i-1/7)^3$. Cauchy–Binet gives $\sum_Tw_TD_T=\det S$. Also $e_3(w)=\sum_T w_T=5/49-5d/14+D_3/3$. Since $w_i\le1/2$, $D_3\le5d/14$. If $d\ge1/20$, then $D_0e_3(w)<1/32$, contradicting the supposition.
5. For $0\le d\le1/20$, put $s'_i=\operatorname{tr}(P_iS)$ and $\bar s'=\operatorname{tr}S^2$. Expanding the pair minors gives
$$
 A=\sum_T w_T e_2(G_T)
   =e_2(S)-\sum_i w_i^2(1-s'_i)
   ={5\over7}e_2(S)-(1-\bar s')d+
     \operatorname{Cov}_{w}(w_i-1/7,s'_i).
$$
Here $1-\bar s'\le2/3$. The standard deviation of $s'_i$ is at most $1/8$ by its spectral range. The second raw moment of $w_i-1/7$ under $w$ equals $d/7+D_3$ and $D_3\le d^{3/2}$. Consequently
$$
 A+C\det S-p^2 e_3(w)\ \ge\
 {25\over112}-{2d\over3}-{1\over8}\sqrt{d/7+d^{3/2}}+{C\over32}
 -p^2\left({5\over49}-{5d\over14}+{d^{3/2}\over3}\right)>0 .
$$
The final strict inequality is checked on 1,000 closed rational intervals covering the entire range, with outward square-root arithmetic. It proves existence of a positive-weight triple with the required inequality. [Uniform verifier](uniform.py)

**Exact cost consequences.** For $Y_i=sK_i/2$ with common trace, the triple costs less than $s(3-f)/2$, giving visibility at least $1-(3-f)/2=7501/10000$. For general supported costs, the loss is at most $\max_i\|Y_i\|_{\rm op}\,(3-f)$, and the available trace allowance is at least $\min_i s_i/4$. Thus the $3/4$ claim holds whenever
$$
 \max_i\|Y_i\|_{\rm op}\le(1250/2499)\min_i s_i .
$$
These are cost-uniformity hypotheses. They are genuine restrictions on the seven-ray theorem.

**Exact additional branches.** If $s_j\ge10s_i$ for distinct labels, use $q_j$ with label $j$ and both perpendicular columns with label $i$. The loss is at most $s_i$, and the allowance is $(2s_i+s_j)/12$. More generally the best repeated-label payoff for $(i,i,j)$ is $(2s_i+s_j)/12-s_i+\lambda_{\max}(Y_i-Y_j)$. If one cost vanishes, assigning all columns to it already works. A geometric condition also suffices for every cost. If three labels carry a positive operator $S_T=\sum_{i\in T} w_iP_i$ with $\kappa(S_T)\le((\sqrt{12}+1)/(\sqrt{12}-1))^2$, whiten those three columns to an orthonormal basis. The squared sine from a basis column to its original ray is at most $((\sqrt{\kappa}-1)/(\sqrt{\kappa}+1))^2$, by the Kantorovich angle inequality for $S_T^{1/2}$. This follows by averaging $(x-a)(b-x)\ge0$ over its eigenvalues $x\in[a,b]$ and minimizing the resulting squared cosine, which gives $4ab/(a+b)^2$. In particular, if some admissible witness puts operator norm at most $3\lambda_{\min}(S)/8$ on the other four labels, $\kappa(S_T)\le16/5$ suffices. These branches include all witnesses supported on just three rays.

## Exact sharp Hesse result and the finite-library obstruction

**Exact Hesse upper bound.** Take a nonsingular Hesse triple with columns of squared norm two in $Z$, and $M=ZZ^*$. Each such $M$ has characteristic polynomial $x^3-6x^2+9x-3$. For the unit columns $A=Z/\sqrt2$, set $d=\operatorname{tr}\sqrt{A^*A}/3$. The diagonal of $\sqrt{A^*A}$ equals $d$ at each index, since this matrix square root is a polynomial of degree at most two in the Gram matrix, whose first two powers have constant diagonals. The positive matrix $d\sqrt{AA^*}$ dominates each column projector $P_i$ of the triple, because $q_i^*(AA^*)^{-1/2}q_i=d$. Hence for **any** assigned orthonormal basis its fidelity sum is at most $3d^2$, with equality for the polar basis. Repeated-label and singular triples span at most a plane and have fidelity sum at most two. The equal isotropic costs give $v\le v_H=(3d^2-1)/2$. Writing $u=\operatorname{tr}\sqrt M$, the symmetric polynomial identity $(u^2-6)^2/4=9+2\sqrt3\,u$ yields $(6v_H-1)^3-12(6v_H-1)-8=0$. The isolated root is the trigonometric expression above.

**Exact Hesse lower bound.** Choose 22 of the optimal polar triples. Each used column has fidelity $d^2$. Impose three real homogeneous equations per label to make its compressed leakage matrix scalar on the two-dimensional orthogonal plane, and one normalization equation. The resulting 22-by-22 system has an exactly positive solution. The archive checks a rational approximate inverse square root $B(M)$ by $B>0$ and $\|MB^2-I\|_F<10^{-9}$, bounding every polar column error. For the square system $Lx=b$ it proves $\|I-RL\|_\infty<1$, using its saved rational preconditioner $R$ and outward error bounds. The residual bound for the approximate masses is strictly smaller than their minimum. The **true** balanced mixture exists and achieves $v_H$ for every cost. Bargmann product checks identify all 36 seven-subsets up to phases, relabeling and common unitary. At the reference, the two full trines have spectrum $3,3/2,3/2$. The common coordinate has twice the expectation of the equal-amplitude perpendicular test direction for **every** reweighting, including use of the seventh ray. This proves $\kappa^*=2$. [Sharp verifier](sharp.py) · [22-triple certificate](hesse-sharp.json)

**Exact six-ray extension.** Two complete Hesse trines on two coordinate planes with one shared axis already pass at $79/100$ using an independent ternary-block certificate. The seventh ray can be arbitrary. The $3/4$ lock persists under any projector displacement of at most $1/50$ per core ray after one common unitary and label matching. For a fixed simulated effect $N$ of trace $t$, $\|N^{1/2}K'\|/\sqrt t\le\|N^{1/2}K\|/\sqrt t+\|K-K'\|$. The checker verifies $(\sqrt{.07}+.02)^2<1/12$. [Six-ray blocks](hesse-blocks.json)

**Exact finite-library separation.** The rationalized version of the archived 0.71216 example has an explicit nonnegative reweighting and a strict sandwich $mI\prec S\prec2mI$. All 56 bases score **below $-1/200$** against one normalized, explicitly supported positive cost, even with arbitrary relabeling. A single rotation of two columns of a polar triple scores **above $1/100$** for that same cost. A separate exact ternary mixture locks every admissible cost at **$79/100$** on those same rays. The ternary characterization follows because a unit-trace qutrit triple summing to $I$ with a rank-one slot has two commuting slots on the remaining plane. With every slot of rank at least two the supported traceless variations have dimension at least nine and only eight constraints, so such a triple is nonextreme.

The verifier uses arithmetic in $\mathbb Q(\sqrt{-3})$. For each static basis it bounds the polar error from an approximate unitary, a positive approximate polar factor and the residual of their product. If $H\succeq hI$, the Procrustes variational inequality gives $\|\operatorname{polar}(A)-U\|_F\le2\|A-UH\|_F/h$ for unitary $U$. It then maximizes the three column scores independently over all seven labels with explicit error allowances. This proves that the scalar fidelity argument cannot extend through the 56 static bases to every cost. [Exact obstruction, rotation and unrestricted simulator](library-barrier.json) · [Checker](certificates.py)

## Float results on the cloud RTX PRO 6000

Both runs used Quadrillion's NVIDIA RTX PRO 6000 Blackwell Server Edition with PyTorch 2.11.0+cu128, double-precision real and complex arithmetic. The first run evaluated 266 initial geometries and two more rounds of 80, using seed 207075. It attacked the inclusive cutoff, zero weights, nearly coincident rays, Hesse perturbations, cyclic orbits, complex changes of geometry and saved adversarial configurations. An independent CPU reconstruction checked unit lengths, nonnegative normalized weights and the eigenvalue ratio of each supplied frame operator. The largest numerical ratio was 2.000000000000006. Of the 426 test configurations, 209 were on the cutoff to $10^{-8}$ and 150 of the initial witnesses had at least one zero weight. These are counts of test records. Floating checks at equality have rounding error. [GPU log](gpu.log) · [Generated seeds](seeds.json) · [Independent replay](replay_search.py)

**Float fixed-library comparison.** The 56-basis family contains 35 triple polar bases and 21 pair bases. The expansion adds up to 105 anchored Löwdin bases. These columns allow free relabeling. The unrestricted solver optimizes over all bases through the ternary semidefinite formulation. The finite-library bisections have coarser resolution.

| Geometry | 56 bases | Expanded library | Unrestricted visibility |
|---|---:|---:|---:|
| Hesse seven-subset | 0.793091 | 0.793091 | 0.7931284 |
| Archived worst 56-basis example | 0.712158 | 0.775879 | 0.7949585 |
| Archived low expanded-library example | 0.745728 | 0.765137 | 0.8048302 |

All 426 configurations were checked with the unrestricted solver at 0.79314. Five borderline Hesse-equivalent records were also bisected. The lowest reproducible unrestricted estimate was **0.793128395**, or **+0.043128395** above the target. No unrestricted failure appeared. Only the exact Hesse argument above determines that value rigorously for a family. [Library benchmarks](cpu-details.json) · [All 426 unrestricted results](all-unrestricted.json) · [Active ternary-block masses](polished.json)

**Float cost search.** The second cloud run took 71 saved costs and two optimized costs from each of the 24 hard geometries. It evaluated the 119 starts and polished them for 500 iterations. G1+ takes the best single complex two-column rotation from the polar and three anchored starts on each triple. For the weighted objective, take the best response within each triple before averaging by its weighted squared volume. Divide by the corresponding weighted trace allowance to report a relative margin. The unrestricted visibility margin, the normalized-cost payoff and this relative weighted margin have different scales.

| Objective at visibility 3/4 | Smallest GPU result | Independent fixed-geometry conic minimization |
|---|---:|---:|
| Maximum G1+ payoff, cost traces sum to one | +0.00510845 | +0.00503677 |
| Relative volume-weighted G1+ margin | +0.01642675 | +0.01593288 |

The two minima occur on different geometries. On the first, the unrestricted visibility is 0.7942917. The best recorded response for the GPU cost starts from the anchored basis on labels $(0,2,4)$, fixes ray 2 at the start and mixes column positions 0 and 1. Its cost traces run from 0.09123 to 0.23113, with largest relative eigenvalue difference about 0.661. On the second geometry, the unrestricted visibility is 0.8645218. The two conic values tabulated above have solver status 'optimal' and are floating estimates. The cross-check of the weighted objective on the first geometry returned 'optimal_inaccurate'. Both raw complex bases and all seven cost matrices in plane coordinates are retained. The two CUDA stages reported 13.61 and 22.60 seconds of computation, excluding transfers and CPU solves. Both allocations were released after retrieval. [GPU geometry results](gpu-result.json) · [GPU cost results](saved-gpu.json) · [Active bases and costs](active-responses.json)

## The remaining proof inequality

**Exact reduction for a cost-dependent response.** Write $A(T,U)=\sum_{a=1}^3(s_{i_a}/12-u_a^*Y_{i_a}u_a)$ for one of the four starts on triple $T$. Choose two assigned columns $W=[u_a,u_b]$ with labels $i,j$, let $D=W^*(Y_i-Y_j)W$, $d=(D_{11}-D_{22})/2$, and $h=D_{12}$. Diagonalizing this two-dimensional Hermitian matrix gives the exact improvement
$$
 g=d+\sqrt{d^2+|h|^2}\ \ge\ 2\max(d,0)+\frac{|h|^2}{s_i+s_j}.
$$
Use zero for the fraction when both traces vanish. For the bound, the spectral gap of $D$ is at most $s_i+s_j$, so $\sqrt{d^2+|h|^2}+|d|\le s_i+s_j$. The term $2\max(d,0)$ accounts for swapping the two column assignments.

For any admissible witness $w$, set $p_T=(\prod_{i\in T} w_i)|\det[q_i]_{i\in T}|^2/\det S(w)$. These weights sum to one by Cauchy–Binet. Define
$$
 R(Y)=\max_{i\ne j}\big((2s_i+s_j)/12-s_i+\lambda_{\max}(Y_i-Y_j)\big).
$$
The remaining candidate sufficient inequality on $R(Y)<0$ is
$$
 \sum_{T:p_T>0}p_T\max_{U,a<b}
 \left(A(T,U)+2\max(d,0)+\frac{|h|^2}{s_i+s_j}\right)\ \ge\ 0 .
$$
Here $U$ ranges over the polar and three anchored starts of $T$. Positive volume makes these starts well defined. It would suffice to find one admissible witness per geometry for which this holds on all residual costs. A weaker sufficient test replaces the weighted average by the maximum over triples and uses the full square-root gain. The residual is constrained by all 42 repeated-label tests simultaneously. A counterexample to the weighted inequality would challenge this proposed proof, and would still require an unrestricted test.

**Float stress test of the proposed step.** Dropping the swap term and ignoring the repeated-label branch produced a feasible cost with relative quadratic score −0.16467 while the full rotated rule gave +0.99901. This cost has a vanishing label and is already resolved exactly by the repeated-label branch. In the two hardest saved geometries we imposed all 42 inequalities $R_{ij}\le0$ inside the cost minimization and kept the swap gain. The weighted quadratic score on its hardest geometry minimized numerically to **+0.001344** in absolute payoff units. The maximum quadratic score on its hardest geometry gave **+0.004138**. A uniform lower bound over complex ray geometries at the inclusive cutoff remains unproved. The next seven-ray proof effort is to bound this weighted directional loss or the full square-root response on the residual. [Quadratic adversary](quadratic-opt.json) · [Residual constrained solves](residual-game.json) · [Residual solver](residual_game.py)

## Reproduction

From the project directory, the following commands replay the archived exact results from outside the checkout. The archive uses only the Python standard library. The second command invokes eight independent mutations, including a changed conditioning claim, Hesse balance, altered separating cost and omitted rotation. All eight were rejected. [Standalone exact verifier](verify_seven.pyz) · [Isolated replay log](replay.log) · [Mutation log](mutations.log)

~~~sh
seven_dir="$PWD/try/qutrit-seven-ray-universal-075"
(cd /tmp && python3 -IS "$seven_dir/verify_seven.pyz")
(cd /tmp && python3 -IS "$seven_dir/verify_seven.pyz" --mutations)
(cd /tmp && python3 -IS "$seven_dir/../qutrit-dstar-and-k7/verify_k7_statement1.pyz")
~~~

The standalone archive SHA-256 is `49317997c820f79d887f51d0ba6ce3f7076d79bdd9cf8fa6ddc7a91c043b2438`. To reconstruct the numerical stages, run the CPU commands with the project solver environment (NumPy, SciPy, CVXPY and Clarabel) from the new folder. Python bytecode writes to archived imports can be disabled as below. The seeds and input costs are also shipped for direct CUDA replay.

~~~sh
cd try/qutrit-seven-ray-universal-075
export PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1
python3 seeds.py
python3 saved_inputs.py
python3 evaluate.py
~~~

On the project's Quadrillion runner, select the RTX PRO 6000 server and upload `cloud_search.py`, `cloud_saved.py`, `seeds.json`, `cpu-details.json` and `saved-costs.json` into the same directory. With CUDA PyTorch, run these two stages from that directory. The second stage reads gpu-result.json from the first stage. Retrieve both result archives, extract their JSON files to the new experiment folder and release the allocation.

~~~sh
nvidia-smi --query-gpu=name --format=csv,noheader
python3 cloud_search.py
python3 cloud_saved.py
sha256sum seven-gpu-results.zip seven-saved-costs-result.zip
~~~

The observed transfer SHA-256 values were `bdcba78cffee0de0960103e278a5e16f660632212c32d3a77049dd7948adb53c` and `ddd22d764279de1ca60df5fea0b19ddb457b1c505ee7f7dcd44ea4c7767801c2` in that order. A fresh ZIP embeds file timestamps, so use these hashes for the archived transfers. Numerical values can also vary slightly across solver or CUDA versions.

Replay the independent analysis from the experiment folder with the same CPU environment. The first two commands reconstruct the geometry checks and evaluate the unrestricted lock. The remaining programs extract responses and test the inequality above.

~~~sh
python3 replay_search.py
python3 polish.py
python3 responses.py
python3 quadratic.py
python3 quadratic_opt.py
python3 residual_game.py
~~~

To rebuild the standalone verifier from the archived exact records, run python3 bundle.py. The optional numerical fitting scripts are fit_certificate.py, fit_sharp.py and fit_barrier.py. Numerical fitting can choose different positive mixtures or active columns depending on the solver version. The standalone proof checks the archived records directly.
