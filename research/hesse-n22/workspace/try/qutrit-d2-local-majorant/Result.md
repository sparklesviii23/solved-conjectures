# Why the unnormalized sum needs additional information

**Analytic obstruction.** A rule that fixes a basis mixture from the three rays alone cannot prove the [unnormalized determinant sum](../qutrit-d2-biased-master/Result.md) at the Hesse visibility. This holds for every positive determinant power, even with isotropic costs. The obstruction uses five rays. It leaves open a rule that uses the resolving weights, the costs or additional frame data. It also leaves the normalized sum open.

## Statement and proof

Let \(p_i>0,\ \sum_i p_iP_i=I/3\), with rank-one projectors. For each unordered independent triple J let \(R_{J,i}\) denote the mean projector assigned to i by some mixture of orthonormal bases. The argument also allows any positive matrices of trace one summing to I on J. Suppose these matrices are fixed when the resolving weights and prices vary, and for **all** such weights and positive prices
\[
 \sum_J \left(\prod_{j\in J}p_j\right)D_J^k
     \sum_{i\in J}s_i\big(\operatorname{tr}[(I-P_i)R_{J,i}]/2-\alpha\big)\le0
 \qquad(k>0).
\]
Here D is the Gram determinant and \(\alpha=(1-v)/3\). Ordering the independent draws just multiplies this expression by six after averaging the matrices over the six orders.

Take a flag f and two orthonormal bases \(a_1,a_2\) and \(b_1,b_2\) of its orthogonal plane, with \(|a_i^*b_j|^2=1/2\) for every i and j. The weights \(3p\) are 1 for the flag, t for each a and \(1-t\) for each b, for any \(0<t<1\). Triples of nonzero determinant consist of the flag and two horizontal rays. A same-basis pair gives determinant one. A cross pair gives determinant \(1/2\).

Since the prices are arbitrary, each individual price coefficient must be nonpositive. In the coefficient of an a label divide by \(p_a p_f\) and let \(t\downarrow0\). The same-basis term vanishes. The mean isotropic loss on the two cross pairs containing this a must be at most \(\alpha\). For each b use \(t\uparrow1\). The very same four cross triples now give the analogous bound for b. Hence the mean of the eight horizontal column losses is at most \(\alpha\).

But for every such cross pair a,b with assigned matrices \(R_a,R_b\),
\[
 \operatorname{tr}P_aR_a+\operatorname{tr}P_bR_b
 \le 1+\operatorname{tr}(P_a-P_b)R_a
 \le 1+1/\sqrt 2.
\]
The first step uses \(R_b\preceq I-R_a\), the second uses \(0\preceq R_a\preceq I\) and the positive eigenvalue of \(P_a-P_b\). Therefore the average isotropic loss of the two columns is at least \((1-1/\sqrt2)/4\). It follows that
\[
 v\le\frac{1+3/\sqrt2}{4}=0.7803300858\ldots < v_H .
\]
For the last strict inequality one may use \(1/\sqrt2<.708\) and \(\cos(\pi/9)>.93\), the latter following from the increasing cubic \(8x^3-6x-1\) for \(x>1/2\). This is an upper bound on this class of rules. The example is a reducible frame and is covered by the [reducible case theorem](../qutrit-flagged-jung/Result.md).

**Implication for linear majorants.** If the local minimum of the unnormalized weighted loss is bounded above by a linear form in the three costs for every triple of positive prices, the isotropic restriction gives a linear majorant of its minimum for all nonnegative price vectors by continuity. There is then one basis mixture whose three loss coordinates are individually bounded by the three coefficients. Indeed, otherwise the compact convex hull of the loss vectors is disjoint from the coordinatewise lower orthant ending at this coefficient vector. Strict separation would give nonnegative prices violating the local majorant. At determinant zero the linear majorant must be nonnegative on the allowed costs. Thus a local linear bound with coefficients fixed from the three rays whose average is nonpositive would imply the ruled-out rule. The argument does not apply when a local majorant is required only on triples that fail other basis tests.

## Floating pilot

[marked.py](marked.py) uses the per-triple unit-trace SDP. For the separation step it maximizes the weighted sum of three dual offsets minus a linear form in the costs, under \(A_i-H-b_i I\succeq0,\ \operatorname{tr}H=0\) and trace sum one. The candidate linear forms use centered and angular terms from [channels.py](../qutrit-matrix-game-six/channels.py). The conditional sign follows by centering or squaring a conditional mean. Repeated geometries are included, even relaxing equality of the costs at a repeated label. This last relaxation makes the test more restrictive. A finite LP penalizes the sizes of nonnegative coefficients and has bounded coefficient ranges.

[prices.py](prices.py) separately sets the three traces equal, still allowing arbitrary directions of the costs, and adds scalar terms for the design defect, collisions, the determinant second moment and pair distance from 1/4. The impossibility proof above uses free prices and makes no assertion about this restricted experiment.

| fit | restriction | fitted visibility |
|---|---|---:|
| [initial](initial.log) | arbitrary traces | .63549 |
| [broad](broad.log) | arbitrary traces, more angular terms | .63999 |
| [isotropic](isotropic.log) | lower eigenvalue fraction .499999 | .75125 |
| [equal](equal.log) | equal prices | .72744 |
| [rich](rich.log) | equal prices, more angular terms | .72921 |

All five fits miss the target on their 512 sampled geometries. These LP values are neither universal lower bounds nor rigorous ceilings. [The replay](audit.log) checks finite matrix inequalities on stored cuts, the spectral floor and the loss of active rows. The larger initial fit encountered a numerical failure during a preliminary separation. The search now rescales the objective and retries with a second solver configuration. No point is silently discarded in the fitted runs.

## Replay

From this directory use Python with NumPy, SciPy and Clarabel. First inspect the saved models. The other commands regenerate the fits. Numerical values can differ with solver settings.

~~~sh
export PYTHONPATH=../qutrit-d2-biased-master:../qutrit-volume-transport:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python3 audit.py
python3 marked.py initial 30
python3 marked.py broad 22 5 6 1 1 7 2
python3 marked.py isotropic 22 4 5 0 1 7 2 .499999
python3 prices.py equal 28 3 4 0 1 7 2
python3 prices.py rich 26 5 5 1 1 7
~~~
