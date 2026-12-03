# Five-ray qutrit map at three quarters

**Exact — the full closed weight band passes.** Every five-outcome complex rank-one qutrit measurement whose five effect traces lie in **[0.58, 0.62]** has a projective simulation at visibility **at least 0.75003**, for every admissible cost. This includes every angle, phase and boundary geometry. At visibility exactly **3/4**, the same argument covers the slightly wider closed band **[0.57992, 0.62008]**. The previously certified narrower band retains its stronger bound.

**Exact — the unrestricted five-ray problem remains open.** All frames have an entry in the map. Some entries still contain physical frames for which this campaign supplies no simulator at 3/4. We isolated an open patch where improving the five individual deletions, even to their true optimal visibilities, cannot close the budget in the construction below. No violation of 3/4 by the measurement itself was established. N22 Statement 2, the uniform seven-ray lock, remains open.

The practical change was to keep track of which outcome produced excess noise. We can discard part of that outcome and restore its missing signal with a binary projective measurement. The combined cost fits throughout the weight band. Farther away from equal weights this particular repair can cost too much. A direct five-outcome simulation can still work there.

## Map and handoff

| Evidence | Region or calculation | Result |
|---|---|---|
| Exact, inherited | Equal weights; all traces in [0.585, 0.615] | Visibility above 0.7503 for equal weights and above 0.75005 across the narrower band |
| Exact, inherited | Two pairs parallel in the qubit complement, each paired trace in [0.58, 0.62] | Visibility above 0.8414 throughout the four-weight cube, including singleton traces from 0.52 to 0.68 |
| Exact, new | All geometries in [0.58, 0.62] | Visibility at least 0.75003 with an empty residual in the band |
| Exact, new | All geometries in [0.57992, 0.62008], or in [0.57, 0.611] | Visibility at least 3/4 for each entire interval |
| Exact, new | Partially collapsed complementary pairs, all 15 pair assignments | Explicit neighborhood at 3/4, also extending outside the main band |
| Exact, new | 21 closed shape boxes, two arbitrary fold phases each | Direct five-label simulations at 3/4; box endpoints and phase seams included |
| Exact, residual | All admissible weights and geometries | Nonempty residual enclosed by 235 mixed extrema rectangles with explicit further exclusions |

**Exact map.** Start with the five physical effects, Hermitian positive semidefinite matrices of rank at most one summing to the identity. Zero effects give all lower-outcome limits. Write each nonzero effect as $E_i=c_iP_i$. Since $0\preceq E_i\preceq I$ and $\sum c_i=3$, the extrema $L=\min c_i,H=\max c_i$ range inside $[0,3/5]\times[3/5,1]$. The global chart stores nine real Hermitian coordinates for each of the first four effects and reconstructs the fifth by subtraction from the identity. The verifier checks this affine reconstruction coefficient by coefficient, including omission of any other label. Positivity bounds each off-diagonal component by one in absolute value. This chart includes every physical tuple, even when a fold chart is singular. All tests are invariant under a common unitary or are applied after matching labels and gauges. The initial queue covers all 13 strata of $\max_i|c_i-3/5|$. Its outermost stratum is already covered by the small-trace theorem.

For the auxiliary shape coordinates, factor the measurement into the rows of a five-by-three isometry and choose a two-column orthonormal complement. The five complementary row weights $a_i=1-c_i$ sum to 2. Their weighted qubit Bloch vectors close to zero. Order the weights and let $x,y$ be the lengths of the resultants of the first and last pairs. The triangles $(a_1,a_2,x),(x,a_3,y),(a_4,a_5,y)$ close, and $0\le x,y\le1$ because each pair of complementary effects sums to at most the identity. Conversely, joining these three triangles with arbitrary folds produces a closed Bloch polygon and hence a complementary isometry. Completing it produces the qutrit measurement up to unitary and row phases. A nondegenerate shape has two circle-valued folds. Collinear triangles, repeated weights and zero resultants are retained in the primary physical chart. For any pair, $x_{ij}^2=(a_i-a_j)^2+4\operatorname{tr}(E_iE_j)$, so the pair tests also work at collapsed configurations.

**Exact accounting.** The 476 projected rectangles consist of 195 ruled out by the sum of the weights, 4 discharged by the smallest weight, 12 discharged by the full-band result, 30 discharged by a uniform mass bound, and 235 requiring the geometric tests. One rules out a rectangle $[l,L']\times[h,H']$ if $4l+h>3$ or $L'+4H'<3$. The verifier independently sweeps the rectangle edges for gaps and overlaps. Closed neighboring faces agree, with file order resolving duplicate ownership. Within a mixed rectangle the ordered predicate and its complement partition the parent at each step. An undecided child remains unresolved. The 235 rectangles give an outer enclosure; their count is not a volume or probability.

**Exact residual specification.** In a mixed rectangle intersect the physical domain with the failure of every predicate in `test_order`. In particular $L>0.13$, $1-H>9L/4000$, every distinct physical pair has squared overlap below $1799/1800$, and the actual-extrema mass bound and geometry-specific deletion criterion fail. Exclude every matched two-pair tube, archived shape box, relative operator neighborhood, joint-deletion cell, and every new direct box. Both circle phases are free subject to these exclusions. The rational endpoints of every rectangle and every direct box, phase conditions, precise archived references and terminal decisions are exported together. [Machine-readable map](map.json) · [Initial queue](initial-queue.json) · [Direct box coordinates](boxes.json)

**Exact witness inside the residual.** In the ordered coordinates $(a_1,a_2,a_3,a_4,x,y)$, take $(.12129,.13397,.46245,.58206,.11263,.43857)$. The original traces there are $(.87871,.86603,.53755,.41794,.29977)$. The two phases are entries 8 and 5, zero-based, of the rational 16-point circle in `fibres.py`. Intersect each shape coordinate and each real and imaginary phase component with the closed interval of radius $10^{-12}$ about its central value, retaining unit phases. Every triangle inequality is strict there. Exact interval checks exclude every direct or inherited positive region in the map, including all 120 label permutations as applicable. Throughout this patch the deletion-repair overhead exceeds **0.4538**, with a budget of **1/3**. The radius is a verified inner example of the open problem. The full enclosure is the residual specification above. [Exact dual records](obstruction.json) · [Patch and exclusion checker](check_escape.py)

## How the band proof works

**Exact.** Put $D_v(E)=vE+(1-v)\operatorname{tr}(E)I/3$, $t_{ij}=\operatorname{tr}(P_iP_j)$, $r_i=\sqrt{1-c_i}$, $g_i=1/r_i-1$, $\lambda=1/(2+\sum r_i)$ and $p_i=\lambda r_i(1+r_i)$. The $p_i$ sum to one. Delete label $i$ and whiten the other four. Survivor $j$ has trace $d_{ij}=c_j(1+c_i t_{ij}/(1-c_i))\ge c_j$. The new four-ray proof gives $b=1689/2000$ whenever all four survivor traces are at least $57/100$. It covers the ordered real corank-one chart by the closed-box interpolation proof, using 2,209 accepted leaves and 2,741 distinct vertices. Each vertex consists of rational projective-simulation blocks and a strictly positive inverse-noise correction. For other deletions the archived global four-ray bound is $41/50$. [Four-ray partition](four/cover.py) · [Exact corner checks](four/verify.py) · [Interpolation derivation](../qutrit-five-equal-cover/Result.md)

Give deletion $i$ unnormalized mass $p_i/b_i$, and add the binary test of $P_i$ with mass $p_i g_i^2(1-c_i)$. On failure distribute to the surviving labels with probabilities $c_jt_{ij}/(1-c_i)$. These sum to one by Parseval. The mixed projectors cancel using $p_i g_i=\lambda c_i$ and $r(1+r)+2(1-r^2)-r(1-r)=2$. The resulting effect is $E_j+c_jW_jI/3$, where


$$
W_j=\sum_{i\ne j}p_i\left[(1/b_i-1)d_{ij}/c_j+3g_i^2t_{ij}\right].
$$


These operations have total mass $1+\bar W$, with $\bar W=\sum c_jW_j/3$. This form also permits distinct certified levels for the five deletions. [Cancellation derivation](../qutrit-five-joint-deletions-580/Result.md)

**Exact selective repair.** Set $T=1/v-1$. Retain a raw outcome $j$ with probability $s_j=\min(1,T/W_j)$, taking $s_j=1$ when $W_j=0$. Add the binary test of $P_j$ with mass $c_j(1-s_j)$. On success report $j$. The retained outcome and success now supply the entire signal $E_j$ and white part $c_js_jW_jI/3$. The discarded raw event plus its matching binary failure is the scalar effect $c_j(1-s_j)(1+W_j/3)I$. Pool these scalar events. The desired extra white amount at each label, $c_j(T-s_jW_j)/3$, is nonnegative. The pool plus any remaining budget has exactly that total mass, so assigning it with classical probabilities realizes the target. Normalizing the total mass $1+T$ gives $D_v(E)$. A sufficient criterion is therefore


$$
\bar W+\sum_j c_j(1-T/W_j)_+\le T .
$$


**Exact uniform bound.** For common $b$, put $k=1/b-1$. Expanding the preceding formula and summing by Parseval gives


$$
W_j=k+\frac{\lambda}{b}\left[(1+2b)\sum_{i\ne j}c_i g_i t_{ij}-(1-b)(1-c_j)g_j\right],\qquad
\bar W=k+\lambda\sum_i c_i(r_i-r_i^2).
$$


Intersect the weight box $[l,h]^5$ with $\sum c_i=3$. Every vertex has at least four coordinates at endpoints. Concavity of $\sum r_i$ gives a uniform upper bound $\lambda_+$ by checking the vertices. Put $A=(\lambda_+/b)((1+2b)g(h)-(1-b)g(l))$. Then $W_j\le k+A(1-c_j)$. Let $m=1-\max_{\rm vertices}\sum c_i^2/3$, a lower bound for the mean of $r_i^2$ under weights $c_i/3$. Jensen bounds the mean of $r_i-r_i^2$ by $\sqrt m-m$ when $m\ge1/4$, and by $1/4$ otherwise. Only indices with $c_j\le c_* = \min(h,\max(0,1-(T-k)/A))$ can have $W_j>T$. Their contribution to the repair mass is at most $c_*/T$ times the maximum over vertices of $\sum_j[k+A(1-c_j)-T]_+$, by convexity. The checker rounds each square root outward, with a square test. It verifies all three weight intervals in the table. [Rational mass bounds](recycle.py)

## Two-pair neighborhoods and direct certificates

**Exact.** At the two-pair reference, the archived visibility is $w=4207/5000$. For any matched physical effects within one percent of each reference trace in operator norm, $(6v-1)/100<(1-v/w)/3$ at $v=3/4$. Positivity of the inverse one-third noise correction gives a simulator throughout this neighborhood, even if traces move.

Here is a test directly on coordinate cells. For the two pairs let $s=a_1+a_2, t=a_4+a_5$, and $e=(s-x)+(t-y)$. Require each paired qutrit trace in $[.58,.62]$ and $e\le1/10000$. For a whole box it suffices to check these upper and lower inequalities over that box. Rephase the two rows of each pair so their inner product is nonnegative. Let $Z$ be the complementary isometry and $H$ the three group columns of the parallel-pair reference, with entries proportional to the square roots of the paired weights. For one pair with normalized overlap modulus $u$, its squared residual outside the group column is $2a_1a_2(1-u)/s\le (s^2-x^2)/(2s)\le s-x$. Thus $e_0=\|(I-HH^*)Z\|_F^2\le e$.

Writing $T_0=H^*Z$, its two-dimensional range has projector $I-ww^*$. The positive difference $I-ww^*-T_0T_0^*$ has trace $e_0$. Each group loses at most $e_0$ under compression, and its diagonal is restored by at most $e_0$ under projection. Each squared entry of $w$ differs from its reference value $(1-s,c_3,1-t)$ by at most $e$. All reference values are at least $0.16$. Aligning phases gives $\|w-w_0\|\le\sqrt3 e/.4<5e$. The distance from the projection of $Z$ to the projection of $HT_0$ is at most $\sqrt e$ by principal angles. The reference complement and the true complement therefore differ in operator norm by at most $\sqrt e+5e$. The qutrit projections obey the same bound. After aligning isometries, row displacement is at most $\sqrt 2(\sqrt e+5e)$. Corresponding row lengths agree. For equal-length vectors of length $\sqrt{c_j}$ the effect difference is at most $\sqrt{c_j}$ times their displacement. Since $c_j\ge.52$, the relative effect error is at most $2(\sqrt e+5e)$. For fixed traces the correction needs only $(v/.708)2(\sqrt e+5e)<(1-v/w)/3$, verified exactly. All pairings, circle phases and degenerate folds obey the same bound. [Boundary proof](../qutrit-five-two-pair-580/Result.md) · [Exact constants](atlas.py)

**Exact direct boxes.** At each angular node, the verifier checks strict positivity, unit trace and identity sum for a rational triple of qutrit slots, and then checks the label sums of their weighted mixture. Such triples are projectively simulable by the ternary qutrit extremality argument. A certified universal level $u=177/250$ absorbs the rationalization error. If the relative node error is $\epsilon$ at fitting level $w$, the exact node level $n$ satisfies $(1-n/w)/3>(n/w)(2/u-1)\epsilon$. A folded row is $a+zb$ with orthogonal pieces. The polygon of rational phase nodes contains the disk of radius $\gamma$, proved by its adjacent chord inequalities. Interpolating to $\gamma z$ costs at most $(1-\gamma)c_j/2$ in effect norm, with unchanged trace. The two folds can be interpolated independently. Interval arithmetic bounds the shape perturbation relative to each central trace by $r$. Each whole box passes

$$
 (2v/u-1)r+(v/u)(1-\gamma)/2 < (1-v/n)/3.
$$

The two grids use $\gamma=193/200,979/1000$. Every one of the 4,144 stored node records participates in the replay. [Checker](fibres.py) · [Certified boxes](boxes.json)

**Exact limit of the deletion method.** Each of the five normalized deletions of the residual patch is a four-ray frame, determined up to equivalence by its four surviving traces. At every point in the patch its optimal visibility is bounded above, respectively, by $0.897,0.875,0.882,0.922,0.897$. For each deletion and each of the 20 triples of output labels with repetition, rational $H,\eta_s$ satisfy $H+\eta_sI\succ Y_{j_s}$. Thus the payoff of any triple for those cost matrices is at most $\operatorname{tr}H+\sum_s\eta_s$. At the asserted upper level, an outward interval lower bound on the target payoff exceeds every allowed triple payoff. Monotonicity then gives the upper bounds on all five optima. Inserting these upper bounds into the mass formula gives a lower bound on the least overhead this construction can achieve. This rules out solving the patch by a finer table of four-ray visibilities. The direct full five-label solver was also applied across the residual strata. Its certified interpolation widths shrink in the uneven-weight regions, and the 21 direct boxes leave this patch outside their union. This is the stopping obstruction for the methods tried. [Dual checker](obstruction.py) · [Direct box widths](boxes.json)

## Cloud calculation and replay

**Float — candidate generation.** The project’s Quadrillion cloud runner used an NVIDIA RTX PRO 6000 Blackwell Server Edition, PyTorch 2.11.0+cu128. Complex five-label feasibility used complex128 matrices and float64 real coordinates. The four-ray chart is real and used float64. Three timed runner stages took **20.1 s**, **20.1 s**, and **24.7 s**, excluding provisioning, transfer and standalone replay.

| Float stage | Work performed |
|---|---|
| Direct, seed 580750 | Ranked shapes across 11 strata, then solved 12 × 12 phase nodes per selected shape. Total 1,584 records. |
| Four-ray, deterministic | 2,741 candidate vertices in batches of 32. The GPU produced 1,887 accepted candidates after 150 iterations and the other 854 after 600. Zero CPU solver repairs. |
| Alternative, seed 750580 | Scored 720 physical candidates in nine residual strata using the geometry-dependent deletion rule. Solved 16 × 16 nodes for each selected shape and an additional near-flag shape. Total 2,560 records. |
| Independent CPU diagnostic | Optimized the five deletion levels at 36 frame/phase choices. Seventeen estimated overheads exceeded 1/3. The maximum was 0.4561174 rounded upward. The patch claim above uses a separate rational dual calculation. |

The initial five-label run selected shapes outside the previously closed [0.585,0.615] band. The four-ray stage raised the certified level across a wider survivor domain. The full-phase boxes are saved as independently reusable certificates, including those subsequently subsumed by the new weight theorem. All proof records were retrieved. The GPU was released and the cloud workspace showed only its CPU environment. [Primary GPU log](gpu.log) · [Four-ray log](four/four.log) · [Alternative search](alt.json) · [CPU diagnostic](optimized-deletions.json)

**Exact replay.** From the project root, run the portable archive from an empty directory under /tmp. It contains the map, integer records, code and inherited certificates. The two invocations need only standard-library Python. The mutation suite checks removal of an extrema cell, relabeling an unresolved rectangle as covered, removal of an angular node, corruption of a positive slot, an overstated visibility threshold, a broken binary restoration, an enlarged tube and a weakened dual certificate.

```sh
proof_dir="$PWD/try/qutrit-five-complete-map"
scratch_dir="$(mktemp -d /tmp/five-map.XXXXXX)"
(cd "$scratch_dir" && python3 -IS "$proof_dir/verify_map.pyz")
(cd "$scratch_dir" && python3 -IS "$proof_dir/verify_map.pyz" --mutations)
```

To rebuild from saved records, run these from the project root. For a fresh proposal run on a Quadrillion RTX PRO 6000 machine, use a scratch copy. The stand-alone replay is independent of the cloud environment and random seeds.

```sh
proof_dir="$PWD/try/qutrit-five-complete-map"
python3 -B "$proof_dir/fit_fibres.py"
python3 -B "$proof_dir/atlas.py"
python3 -B "$proof_dir/bundle.py"
```

```sh
# On the cloud RTX PRO 6000, starting at the project root
proof_dir="$PWD/try/qutrit-five-complete-map"
run_dir="$(mktemp -d)"
cp -R "$proof_dir/." "$run_dir/"
(cd "$run_dir" && OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B gpu.py)
(cd "$run_dir/four" && OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B gpu_cover.py)
(cd "$run_dir" && OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B alt.py)
(cd "$run_dir" && python3 -B fit_fibres.py && python3 -B atlas.py)
```

The standalone archive SHA-256 is `63b3ef5488416f2d0e204044c5868cffd53e80766a7abc1254af366a2774e5e5`.

The optional CPU dual fitting uses NumPy, Clarabel and CVXPY with the project's `qutrit-disproof-hunt/full_sdp.py`. Run `diagnose.py` and `fit_obstruction.py` in the campaign layout to regenerate the diagnostic and upper certificates. The portable verifier checks the saved rational records without those dependencies. [Standalone archive](verify_map.pyz) · [Replay transcript](replay.log) · [Fault-injection transcript](mutations.log)

**Seven-ray handoff.** The full five-ray theorem and the seven-ray lock are separate proof obligations. The next agent can immediately attack Statement 2 at the inclusive cutoff $\kappa^*\le2$, using the existing seven-ray prompt. The closed five-weight band is available as a lemma wherever a normalized five-effect subproblem actually meets its hypotheses. For the remaining five-ray work, prioritize a direct full-frame interpolation or simulation with a larger certified radius in the explicit residual patch. [Seven-ray handoff](../qutrit-n22-handoff-prompts/02-prioritize-seven-rays.txt)
