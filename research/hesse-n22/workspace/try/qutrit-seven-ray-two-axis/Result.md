# Can a two-axis rotation always rescue a seven-ray case?

**Verdict.** The universal seven-ray rotation claim and N22 Statement 2 remain open. The cloud RTX PRO 6000 found no failure of the rotation rule. We now have exact all-cost certificates for all 37 distinct geometries among its 56 finalist records. We also have an exact counterexample to the proposed proof by averaging with an arbitrary admissible set of conditioning weights. The difference matters on the very same seven rays. [Exact verification log](verification.log) · [GPU finalist index](fixed_cloud_index.json)

## What the rule must do

**Exact definitions.** Write $P_i=q_iq_i^*$ for the seven unit-ray projectors in $\mathbb C^3$. Admissibility means there are weights $w_i\ge0$, summing to one, with $S(w)=\sum_i w_iP_i$ positive definite and $\lambda_{\max}(S)\le2\lambda_{\min}(S)$. The costs satisfy $Y_i=(I-P_i)Y_i(I-P_i)\succeq0$, $s_i=\operatorname{tr}Y_i$ and $\sum_i s_i=1$. At visibility $3/4$, a basis $u_a$ with labels $\ell_a$ succeeds when its payoff

$$
\Phi=\sum_{a=1}^3 \bigl(s_{\ell_a}/12-u_a^*Y_{\ell_a}u_a\bigr)
$$

is nonnegative. It may choose its basis and labels after seeing the cost. A zero cost on any one label already gives a successful one-label choice. The best two-label score $R$ is the maximum over the 42 ordered pairs $(i,i,j)$ after optimizing the basis. We seek a two-axis rotation when every repeated-label choice loses. [Seven-ray formulation and reduction to N22](../qutrit-seven-ray-universal-075/Result.md)

**Exact rule tested.** For each of the 35 triples, start from its polar orthonormal basis or one of its three orthonormal bases constructed by fixing an input ray and projecting the other two. Keep one basis column and freely rotate the other two by a complex $2\times2$ unitary, with labels attached to the original columns. For a fixed cost the optimum of each two-column problem follows from a two-dimensional Hermitian eigenvalue. Write $M_T$ for the greatest payoff on triple $T$, maximizing over these starts and pairs. The proposed conclusion is $\max_T M_T\ge0$ whenever repeated labels lose. The numerical search evaluates all 420 start-and-pair choices per cost. Each exact neighborhood certificate verifies that the starts it uses exist. [Rotation definitions and neighborhood argument](fixed_proof.md)

## What failed in the proposed inequality

**Exact.** One explicit seven-ray geometry admits two strict conditioning witnesses $w_-$ and $w_+$. Hold all seven rays and all seven cost matrices fixed. Every cost has positive trace. For a witness $w$, give each triple probability $p_T(w)=|\det[q_i]_{i\in T}|^2\prod_{i\in T}w_i/\det S(w)$.

| Test at visibility $3/4$ on the same cost | Certified payoff |
|---|---:|
| Best of the 42 two-label choices | $<-1/20000$ |
| Average $\sum_T p_T(w_-)M_T$ | $<-1/4000$ |
| Average $\sum_T p_T(w_+)M_T$ | $>1/75$ |
| Best individual rotation $\max_T M_T$ | $>1/75$ |

These are bounds on the **fully optimized rotation on each triple**. Even giving every triple its best response cannot save the average under $w_-$. The witness $w_+$ can be chosen before the costs and gives a nonnegative weighted payoff for **every** admissible cost on this geometry. An independent exact certificate using only labels 1, 2 and 3 raises the all-cost central visibility guarantee to **0.804522**. It still guarantees $3/4$ after each of those three projectors is moved by operator norm at most **0.009087**, with the other four rays arbitrary. Labels in the data are zero-based. [Rational rays, costs and both weights](cpu_witness.json) · [Weighted proof and derivation](cpu_witness.md) · [Three-label certificate](fixed_proof.md)

## What the cloud search found

**Float.** Both stages ran on an NVIDIA RTX PRO 6000 Blackwell Server Edition using PyTorch 2.11.0+cu128, float64 and complex128, in batches of 32. The first stage searched archived, random and perturbed configurations over eight rounds. The targeted stage started from 49 adversarial inputs and examined each original and 12 perturbed geometries. Each stage optimized costs separately for the best individual rotation and for a cheaper quadratic lower bound on the weighted average. The timings are recorded search times. Inputs and geometry repeats count as search records.

| Float cloud stage | Records | Smallest best-individual payoff | Smallest weighted quadratic bound | Search time |
|---|---:|---:|---:|---:|
| Broad search and polish | 1,889 | +0.0028355274 | +0.0006126211 | 43.57 s |
| Targeted adversaries and neighbors | 637 | +0.0025316134 | −0.0016680904 | 36.57 s |

**Float.** The target is zero payoff at $3/4$. The GPU used isotropic cost mixing during search to retain costs strictly inside the repeated-label failure region and independently recomputed the repeat score by Hermitian eigensolve. All polished entries had $R\le-0.000002$ to the recorded precision. At the hardest targeted cost, R was approximately −0.000002000007. An independent residual-constrained conic solve on that geometry reduced the best rotation payoff to **+0.0025305599**. The unrestricted visibility estimate on that geometry was **0.79118309**. These two numbers use different units. [Broad GPU output](rotation-results.json) · [Targeted GPU output](targeted-results.json) · [Independent conic solves](cpu_gpu_targeted.json)

**Float.** Sixty of 637 targeted records had a negative weighted quadratic bound. Checking the 49 original submitted costs directly also produced a negative volume-weighted average for the fully optimized triple payoffs, as low as **−0.0003608981**. The rational counterexample above makes the sign independent of GPU rounding or a loose quadratic estimate. [Targeted cloud log](targeted.log) · [Counterexample construction](cpu_witness.md)

## What is proved for every cost

| Exact domain | Certified visibility | Extent |
|---|---:|---|
| All 37 distinct GPU finalist geometries | $\ge3/4$ | Explicit positive-radius neighborhoods of every finalist. On the hardest targeted geometry, labels 0, 2 and 3 can each move by **0.000519** in projector norm and the other four can be arbitrary. [Case table and proof](fixed_proof.md) |
| A conditioned subset consisting of one ray and rays in its orthogonal plane | $\ge0.753$ | Other rays arbitrary. An explicit near-orthogonality test gives $3/4$ on a larger set. [Flag and plane proof](fixed_flag_proof.md) |
| Two symmetric triples sharing one axis, each with squared axial amplitude $x\in[1/5,1/2]$ | $\ge0.76$ | Seventh ray arbitrary. The $3/4$ guarantee survives independent projector movements of up to $1/1000$ on all six rays. [Two-trine family](uniform_branches.md) |
| All 36 seven-ray Hesse subsets | $\ge3/4$ | Every projector can move independently by up to $1/180$. This branch uses polar starts. Requiring the unchanged axis to be an input ray would already fail at Hesse. [Hesse certificates](fixed_proof.md) |

**Exact, with a cost restriction.** Every admissible seven-ray geometry reaches **0.75186** for equal isotropic costs. A quantified neighborhood of costs around isotropy also reaches $3/4$. The unrestricted-cost results above cover specific geometry families. We do not have a bound on the fraction of all admissible geometries they cover. [Volume bound and precise cost condition](uniform_branches.md)

**Exact certificate method.** A geometry-specific mixture of permitted rotated bases gives effects $E_i$. The checker proves $(I-P_i)E_i(I-P_i)\preceq (\operatorname{tr}E_i/12)(I-P_i)$ simultaneously for all used labels, with explicit margin where a radius is claimed. Multiplying by the supported costs and summing proves the expected payoff is nonnegative. At least one actual basis in the mixture therefore reaches the target for each cost. For GPU centers, the checker turns the stored binary coordinates into exact normalized rational projectors. These all-cost results hold regardless of which weights established admissibility or how thoroughly the GPU explored the costs. [Exact checker method](fixed_proof.md)

## Where to go next

**Open proof target.** Choose the triple probabilities from the geometry. The strongest immediate lead is to find, for every remaining geometry, one fixed mixture of repeated-label responses and permitted rotations satisfying the seven effect inequalities above. This formulation allows cost-dependent choice of an individual response while checking all costs at once. It also permits the polar starts needed near Hesse. A more restrictive intermediate conjecture would require the probabilities to come from **some** geometry-dependent conditioning witness. The two-witness example verifies that intermediate conjecture on one geometry and rules out imposing it on **every** admissible witness.

**Proposed next experiment.** Outside the certified regions, optimize the mixture masses freely and independently solve the residual-constrained cost problem on each hard geometry. A strictly positive leakage margin gives a candidate for another exact neighborhood. To disprove the actual rotation rule, an admissible geometry and one common cost must have strictly negative upper bounds on every repeated-label response and on every allowed triple rotation. A negative weighted average alone cannot supply that result.

## Reproduction

**Exact standalone replay.** From the repository root, the bundled verifier can be run on its own. It uses standard-library Python. Seven component checks passed from a temporary working directory, and all 27 injected mutations were rejected. The derivations accompanying the executable arithmetic checks are linked above. [Single-file verifier](verify_rotations.pyz) · [Successful checks](verification.log) · [Mutation log](verification-mutations.log)

~~~sh
exp="$PWD/try/qutrit-seven-ray-two-axis"
(cd /tmp && python3 -IS "$exp/verify_rotations.pyz")
(cd /tmp && python3 -IS "$exp/verify_rotations.pyz" --mutations)
~~~

**Float cloud replay.** From the repository root, prepare the broad-stage input using the archived predecessor. Transfer the resulting archive, targeted.py and targeted-input.json to one working directory on a CUDA-enabled RTX PRO 6000 with NumPy and PyTorch. The two GPU runners enforce the device requirement. After the runs, extract rotation-results.json from rotation-results.zip for the CPU command below. The original allocation was released after the outputs were returned.

~~~sh
exp="$PWD/try/qutrit-seven-ray-two-axis"
python3 "$exp/pack_cloud.py" /tmp/n22-rotation-input.zip
~~~

~~~sh
# On the cloud GPU, from the directory containing the three input files
python -m zipfile -e n22-rotation-input.zip .
nvidia-smi --query-gpu=name --format=csv,noheader
OPENBLAS_NUM_THREADS=1 python -u rotation_gpu.py > rotation.log 2>&1
OPENBLAS_NUM_THREADS=1 python -u targeted.py > targeted.log 2>&1
python -m zipfile -e rotation-results.zip .
~~~

**Float independent CPU replay.** From this experiment folder in the checkout, using Python with NumPy, SciPy and Clarabel, re-solve every distinct finalist against the cost constraints and the unrestricted solver. [Broad conic results](cpu_gpu_finalists.json) · [Targeted conic results](cpu_gpu_targeted.json)

~~~sh
OPENBLAS_NUM_THREADS=1 python3 cpu_finalists.py /tmp/n22-rotation-finalists.json \
  rotation-results.json targeted-results.json
~~~

**Archive integrity.** SHA-256 digests of the returned broad and targeted archives are respectively

~~~text
2b9e042a9490d0090ce44246e51d53ca0b70653d1980d477c42a43d7184ab8a5
33e8c99a14e57e2c526284dc4ad7f9c50f2579e30e954b78bb8db5f9ce4082a9
~~~

[Broad cloud archive](rotation-results.zip) · [Targeted cloud archive with both executed runners and logs](targeted-results.zip)
