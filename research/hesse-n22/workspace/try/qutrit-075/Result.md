# Unrestricted projective simulation for qutrit measurements

**Every finite complex qutrit POVM is projectively simulable at $v=177/250=0.708$.** This raises the prior project bound $141/200=0.705$ by $3/1000$. The unrestricted $3/4$ benchmark remains open. No separating measurement at $3/4$ was found.

The conditional pair strategies, earlier distinct-triple branch and trace certificates, taken on their own, certify $707/1000$, a gain of $1/500$ over the prior bound. At $0.708$ the proof also uses a basis with a planted ray and a simulated qubit measurement on its complement. Its two exact middle intervals are $[0.410,0.450]$ and $[0.450,0.480]$. The left join uses an optimized-pair certificate on $[0.403,0.411]$ and the right join one on $[0.479,0.491]$. The certificate collection covers every other minimum trace through the previously certified tails. [Optimized pair proof](pair/Pair.md) · [Planted-qubit proof](independent/Independent.md) · [Trace-slope proof](transport/Trace-slopes.md)

The $1/500$ is the gain of the whole pair-based proof with its refitted tables. Its separate contributions from reoptimization, trace partitioning and the retained normal term have not been determined. Turning off the optimized in-plane choice breaks two specific rational profiles. The changed sign is certified at an explicit point of the relaxed pair domain. This ablation certifies a dependency of those tables; it gives no upper bound for an independently refitted polar method. [Exact ablation](pair/ablation.py)

For a finite complex qutrit POVM, projective simulation allows a mixture of orthonormal-basis measurements with classical output assignments. The noise is $D_v(X)=vX+(1-v)\operatorname{tr}(X)I/3$. All results below preserve the original outcome labels. The dimension, the noise map and the normalization of the costs are the same in the separate branches.

## From a general measurement to a certified interval

If some noisy measurement were separated from the projective hull, take an extremal maximizer of the separating witness over all noisy POVMs. The Helstrom dual gives positive complementary costs $A_i$ annihilating the contact effects. Spectral refinement and a vertex of the frame-weight polytope give at most nine kernel rays. Use $\sum_i p_iP_i=I/3$, $s_i=\operatorname{tr}A_i$, $\sum_i p_i s_i=1$ and $m=\min_i s_i$. For a labeled basis with effects $M_i$ its surplus is $\sum_i[(1-v)s_i\operatorname{tr}M_i/3-\operatorname{tr}(A_iM_i)]$. A nonnegative surplus rules out strict separation. A projective mixture with nonnegative mean surplus guarantees such a basis. The zero-cost and singleton cases are included by the contact reduction or the elementary constant-label test. [Contact reduction](../directional-selection/Strict-counterexamples.md) · [Earlier conditional proof](../free-mass-cover/recovery/conditional-pair/Conditional-pair.md)

On the plane of two selected rays put $x=\operatorname{tr}(P_iP_j)$, $a=\operatorname{tr}(A_iP_j)$ and $b=\operatorname{tr}(A_jP_i)$. The two compressed costs have rank at most one. Diagonalizing their difference gives the minimum total cost before the trace offsets,
\[
 \frac{a+b-\sqrt{(1-x)(a+b)^2+x(a-b)^2}}{2(1-x)}.
\]
The sampler assigns zero probability to $x=1$. The polar columns already attain this value when $x=0$ or $a=b$. For $0<x<1$ and $a\ne b$ the improvement is strict. If either cost vanishes, the minimum is zero. Choosing the optimal axes preserves the perpendicular column. Conditional on its first label $i$, that column has mean projector $(I-P_i)/2$. For a least-trace default $d$, the conditional gain previously dropped was $\operatorname{tr}(A_dP_i)/2$, with mean $m/6$; the full expectation with variable multipliers needs the weighted row inequalities. [Distinguished minimum-label calculation](default/Distinguished-label.md) · [Optimized pair checker](pair/optimal.py)

The finite tables certify inequalities on continuous regions of weights, traces, overlaps and pair costs. The fitted coefficients and feasibility statuses from a numerical solver have no role in final acceptance. A table at a higher visibility is applicable on the same normalized-cost interval at any lower visibility, since the trace allowance for the very same labeled measurement increases. The verifier tests the union of closed intervals, including both endpoints of every join.

## How much is covered at three quarters

Write $e_i=\lambda_2(A_i)/s_i$ for the smaller eigenvalue on $P_i^\perp$ divided by trace, and $a_i=1-2e_i$. At $v=3/4$ the following sufficient conditions have exact checks.

| Condition on the tuple | Certified range |
| --- | --- |
| Every cost is close to rank one | $\max_i e_i\le (4/\sqrt{21}-3/4)/(1+8/\sqrt{21})$, approximately 0.04474984 |
| Every cost is close to isotropic on its two-plane | $\max_i a_i\le1/24$, equivalently $\min_i e_i\ge23/48$ |
| Trace-weighted mean anisotropy, arbitrary traces | $\sum_i p_i s_i a_i\le77/2423$ |
| Minimum trace alone | $m\le1953/10000$ |
| Joint minimum trace and mean anisotropy | For example $m\le1/4$ and $\sum_i p_i s_i a_i\le7/25$, or $m\le3/10$ and $\sum_i p_i s_i a_i\le4/25$ |
| Nine contact directions near a rotated Hesse frame | Each reference ray matches a labeled contact with squared projective distance at most $599/33047$ |

The proof for weighted polar bases works for complex phases and unequal traces. It gives conditional isotropic visibility at least $7577/10000$ with nine contacts. The corresponding uniform trace-weighted anisotropy guarantee is $77/2423$. Subframes, equal traces and smaller support allow wider ranges. The new mixed trace and anisotropy test uses a directional bound inside the pair majorant. [Spectral and geometric tests](poles/Poles.md) · [Joint trace and anisotropy bound](tails/Trace-dependent.md)

At fixed $m$, another passing condition is $\max_{i\ne j}\operatorname{tr}(P_iP_j)\le1-(2/3+m/2)^2$. A symmetric-square identity also bounds deviations of the directional costs from the isotropic angular moment in terms of the frame potential and the same trace-weighted anisotropy. [Derivation and separate rational check](tails/Directional-moment.md)

## What blocks the argument at three quarters

There is an explicit physical example at $m=1$ with every $e_i=79/200$: let $P_{xz}$ be the projector on $X^xZ^z(0,1,-1)/\sqrt2$, for $x,z=0,1,2$ and the usual qutrit shift and clock. Put $R_x=|x\rangle\langle x|$ and $A_{xz}=(121/200)R_x+(79/200)(I-P_{xz}-R_x)$, with $p_{xz}=1/9$. The seed is orthogonal to $|0\rangle$, so each $A_{xz}$ has the required kernel and spectrum. The fixed distinct-triple average achieves only about $0.736164$ and every pair-normal assignment fails at $0.75$, even after optimizing its axes and its labels. This example misses the scalar pole cuts. The genuine volume-polar mixture passes it. It therefore identifies where substituting scalar bounds for the actual directional leakage loses information. [Exact Hesse test](poles/Poles.md)

There is also a converse lesson from the earlier nine-label unequal-trace fixture. Its $m$ lies strictly between $0.39735$ and $0.39736$, with each $e_i$ between $0.11$ and $0.17$. The optimized two-dimensional basis with retained normal passes at $0.75$ on pivot 5 with surplus greater than $113/1000$. The scalar cuts alone could have left this tuple in the search. [Exact fixture replay](independent/verify_fixture.pyz)

In general the quantities $m$, $\max e_i$ and $\min e_i$ do not identify the tuple. An outer description of the outstanding region follows by reversing all the sufficient tests above and intersecting their failure sets. For common spectra this requires $e_*<e<23/48$ and $m>1953/10000$, with additional restrictions from the weighted mean, the joint trace tests, and the geometry gates. For heterogeneous spectra the first two failures require $\max_i e_i>e_*$ and $\min_i e_i<23/48$; different labels can realize them. No exact worst tuple for the full hybrid, or physical tuple defeating every labeled basis at $3/4$, has been established. At the intermediate visibility $0.71$, the nine-contact trace certificates currently leave $44/125<m<137/250$, or $0.352<m<0.548$. This is the gap in the unrestricted trace-only cover. Prior seven-contact certificates already cover the full interval. A targeted optimized-pair fit over $[0.404,0.410]$ at $0.71$ produced a positive numerical margin but failed the rational test on the pair of grid nodes $(0,0),(6,9)$. The saved negative polynomial evaluations identify failures of the rounded local inequalities. [Exact rejection data](pair/research/locate_71_rejection.log)

The remaining universal step is to control the directional leakage of the volume-polar ensemble on the same costs when the optimized conditional bases fail.

## Reproduce the result

Run `python3 -IS verify_qutrit_075.pyz` in this directory, or supply the absolute archive path from an empty directory. The archive includes rational data, integer polynomial checks, the needed earlier certificates, and the slab and physical-fixture replays. The option `--pair-only` replays the unrestricted $707/1000$ proof using the pair and earlier triple strategies. The option `--all` additionally checks stored higher-visibility bands and prints their interval unions. Numerical fit scripts are separate from the proof. [Standalone verifier](verify_qutrit_075.pyz) · [Replay transcript](replay.txt)
