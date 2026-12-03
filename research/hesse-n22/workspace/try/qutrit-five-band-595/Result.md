# Five-ray qutrit frames with trace weights from 0.595 to 0.605

**Exact.** Every rank-one qutrit POVM with four effects of trace at least $119/200$ is projectively simulable at visibility $21/25=0.84$. Every rank-one qutrit POVM with five effects of traces in the closed interval $[119/200,121/200]$ is projectively simulable at visibility strictly greater than $18781/25000=0.75124$. The latter exceeds $3/4$ by more than $0.00124$. The simulator works simultaneously for every admissible cost. All geometries, phases and endpoints in the stated band are covered. The uncovered set within this band is empty.

## Computation and checks

| Stage | Result |
|---|---|
| Float candidate search | NVIDIA RTX PRO 6000 Blackwell Server Edition, float64, batches of 32 |
| Float solver work | 1,727 vertices at 120 iterations and 76 at 480 iterations, 8.5 seconds in the adaptive runner |
| Candidate provenance | All 1,803 proposals came from this CUDA run, with zero CPU solver fallbacks |
| Exact four-ray cover | 1,349 closed leaves, including 1,053 of side 1/128, 244 of side 1/64 and 52 of side 1/32 |
| Exact replay | Standard-library Python from /tmp on the cloud instance and again locally with the same archive |
| Mutation checks | Both replays rejected a missing corner, an invalid positive slot, a wrong binary coefficient, a bad square-root enclosure and an overstated visibility |
| Archive SHA-256 | fe5d6435b7d34e8bb716a8109a31e451c2d2a33dd289324fb58230257067c791 |

The cloud output lives in the Quadrillion workspace folder n22-five-band-595. The GPU was released after the cloud verification. The local archive includes the verifier code and all vertex records.

## Why this covers the continuum

**Exact four-ray step.** The Gram matrix of a four-column qutrit Parseval frame is $I-zz^*$ for a unit vector $z$. Rephasing columns and permuting labels gives real, nonnegative, ordered coordinates. The trace floor is equivalent to $z_4^2\le81/200$. The verifier covers the resulting compact three-dimensional domain in the chart $s_i=z_i/(1+z_4)$. On each accepted box it checks rational simulators at all corners and a strict interpolation bound throughout the interior. Corner validation checks positive principal minors, exact mixture normalization, and a positive residual that the universal $1/3$ simulator realizes. The domain pruning and interpolation inequalities both use the new trace floor of $119/200$. The complete chart argument and residual inequalities are given in the [four-ray interpolation proof](../qutrit-five-equal-cover/Result.md).

**Exact five-ray step.** Write $E_i=c_iP_i$, where $P_i$ is a unit-trace rank-one projector and $\sum c_iP_i=I$. Delete one ray and normalize the other four by congruence with $(I-c_iP_i)^{-1/2}$. The surviving trace at label $j$ is
$$
c_j\left(1+\frac{c_i}{1-c_i}\operatorname{tr}(P_iP_j)\right)\ge c_j\ge119/200 .
$$
Each such quadruple is therefore covered at $b=21/25$. To combine the simulations, write $r_i=\sqrt{1-c_i}$, $g_i=1/r_i-1$ and $\lambda=1/\sum_i r_i(1+r_i)$. Delete label $i$ with probability $p_i=\lambda c_i/g_i$. Add a binary projective test on $P_i$ with unnormalized mass $b p_i g_i^2(1-c_i)$. Report $i$ on success. On failure report $j\ne i$ with probability $c_j\operatorname{tr}(P_iP_j)/(1-c_i)$. This cancels the mixed projector terms label by label. The signal becomes $bE_j$ since $r(1+r)+2(1-r^2)-r(1-r)=2$. The remaining term for each label is a scalar times the identity. Label-only random outputs bring these scalars to a common multiple of $c_j$. The [weighted reduction](../qutrit-five-near-equal-band/Result.md) derives the exact coefficients.

For $l=119/200$, $h=121/200$, let $r_-$ bound $\sqrt{1-h}$ from below and $r_+$ bound $\sqrt{1-l}$ from above. Set $g_+=1/r_--1$ and $g_-=1/r_+-1$. A common white-noise coefficient and the resulting visibility are
$$
 w=1-b+\frac{(1-l)[(1+2b)g_+-(1-b)g_-]}{5r_-(1+r_-)},
 \qquad v=\frac{b}{b+w}.
$$
The checker verifies the outward rational square-root bounds by squaring and obtains
$$
 v=\frac{89548400479647026938263163076143652808539122881}
 {119199512456608540878965459102551967629213241525}
 >\frac{18781}{25000}>\frac34.
$$
This is a certified lower bound on the optimal visibility.

## Reproduction

From the repository root, run the portable verifier with one command.

```sh
proof_dir="$PWD/try/qutrit-five-band-595"
(cd /tmp && python3 -IS "$proof_dir/verify_band_595.pyz")
```

Running the bundle builder also exercises all five injected mutations and checks their exit status. To generate fresh records on an RTX PRO 6000 with CUDA PyTorch, NumPy, SciPy and Clarabel installed, stage the solver in a scratch directory.

```sh
proof_dir="$PWD/try/qutrit-five-band-595"
run_dir="$(mktemp -d)"
cp "$proof_dir"/*.py "$run_dir/"
cp try/qutrit-five-equal-cover/{gpu_cover.py,propose.py} "$run_dir/"
cp try/qutrit-disproof-hunt/full_sdp.py "$run_dir/"
(cd "$run_dir" && OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 gpu_cover.py && python3 bundle.py)
```
