# Six-outcome qutrit simulation at the Hesse visibility

[Paper](paper.pdf) · [LaTeX source](paper.tex) · [Run the checks](verify.sh) · [Verification record](verification.txt)

**Status.** Partial results. The general six-outcome conjecture remains unresolved here. The proofs below give direct simulations for several families and restrict how a counterexample could arise.

## Question

For a qutrit measurement $E_i\succeq0$ with $\sum_i E_i=I_3$ and at most six outcomes, can the noisy effects
$$
v_H E_i+\frac{1-v_H}{3}\operatorname{tr}(E_i)I_3,
\qquad
v_H=\frac{1+4\cos(\pi/9)}6=0.793128413857\ldots
$$
always be simulated by a random orthonormal basis with outcome labels assigned to its columns? Repeated labels are allowed.

## What the results establish

The [contact test](six.md) describes the obstruction obtained by separation. In the six-ray case the optimizing effects are $a_i u_i u_i^*$ for unit vectors $u_i$ and positive weights $a_i$. A strict separator requires costs $A_i\succeq0$ with $A_i u_i=0$ such that **every** basis $e_b$ with labels $j_b$ incurs strictly positive loss
$$
\sum_b\left(e_b^* A_{j_b}e_b-\frac{1-v_H}{3}\operatorname{tr}A_{j_b}\right).
$$

| Constraint on a putative six-ray separator | Proof |
|---|---|
| Every weight lies strictly between $0.133248$ and $0.984$, and each pair sums to more than $0.468$. | [Deletion](six.md) and [heavy contacts](heavy.md) |
| The largest squared triple determinant exceeds $0.445$ and is below $0.69605358739517\ldots$, the exact single-triple threshold at $v_H$. | [Stability](stability.md) and [arbitrary costs on a triple](contact-triples.md) |
| At least one cost has $\lambda_{\max}(A_i)>0.51075\operatorname{tr}A_i$. In particular isotropic costs with arbitrary prices are excluded. | [Simultaneous angular bound](angles6.md) |

The weight bounds use the [four-ray input](direct_rays.md) included here and the external [five-outcome visibility bound of 0.796](https://github.com/sparklesviii23/solved-conjectures/blob/ea53375655aadf8d3ab74740504389733705e152/research/hesse-n22/workspace/try/qutrit-five-outcome-796/Result.md). The external certificate is assumed in these bounds and is outside this replay.

The [sharp determinant theorem](max-volume.md) shows that the largest squared determinant is always at least $4/9$. Equality singles out two intersecting trines. Their [exact visibility](double.md) is $0.82861900907045\ldots$. Direct simulations also cover [two circles with arbitrary phase distributions](circles.md) and [specified tilted tetrahedral families](tilted.md).

## Further proof guide

- [Moment estimates](volume.md), [balanced frames](balanced-volume.md) and the [five-ray deletion estimate](five-volume.md) give additional geometric constraints.
- [Balanced](polar-six.md) and [weighted polar bounds](polar-weighted.md) control equal-price isotropic costs. The [three-angle test](angular-triples.md) accommodates different angular budgets.
- The [four-label obstruction](four-labels.md) explains why choosing four labels before learning the costs can fail. The example itself passes the six-label test.
- The [auxiliary lemmas](four-ray-input.md) and [direct four-ray proof](direct_rays.md) support the filtering estimates.

The main remaining case permits arbitrary anisotropic costs. Excluding a particular class of separating costs does not by itself construct a simulation for every measurement.

## Replay

Use Bash, Python 3.10 or later and a C++17 compiler available as `g++` with 128-bit integer support. From this directory run

~~~sh
./verify.sh
~~~

The [script](verify.sh) replays the included arithmetic certificates and builds the overlap-graph checker in a temporary directory. The mathematical arguments in the chapters and the external input identified above remain separate from these checks. No proof assistant is required.

## Context

See the [Open Quantum Problems N22 catalogue](https://openquantumproblems.com/p/N22), the [original article](https://doi.org/10.1103/slt1-gfv6) and the [research discussion](https://github.com/sparklesviii23/solved-conjectures/issues/43).
