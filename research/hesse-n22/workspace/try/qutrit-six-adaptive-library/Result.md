# Guaranteed neighborhoods of 33 six-ray systems

**Exact restricted theorem.** Each record in [proof.gz](proof.gz) specifies six nonzero Gaussian integer vectors and six radii. Let $P_i$ be the projector onto vector $i$ and divide each stored radius by $10^7$ to get $r_i$. For any six rank-one projectors $X_i$ with
$$
 \|X_i-P_i\|_{\rm op}\le r_i\qquad (0\le i<6)
$$
and any PSD costs $A_i$ satisfying $A_i X_i=0$, a labelled orthonormal basis has loss at most zero at visibility $79313/100000>v_H$. There is no assumption on frame weights. Permutations and a common unitary are free. The same assertion holds if these six rays occur as a subset of a larger system, since its additional labels can be ignored.

The smallest certified radius across all entries is $0.0034193$. The [table of exact radii](proof.log) gives a common radius of $0.0929743$ for the center labelled Two-Trine, $0.1679857$ for the icosahedral center, and $0.0232797$ at the split-flag center. These centers are the actual integer rays stored in the file. The names describe the sources before rounding. For the unrounded Two-Trine geometry see the [separate analytic calculation](../qutrit-biquadratic-balance/Result.md).

## Replay

Only [verify.py](verify.py) and [proof.gz](proof.gz) are needed for the theorem. [audit.py](audit.py) supplies optional [negative controls](audit.log). Run with Python 3.10+ and the standard library, with assertions enabled.

~~~sh
python3 -IS verify.py proof.gz
python3 -IS audit.py
~~~

## Why the integer checks suffice

A record contains a name, six vectors, a list of weighted assignments, and six pairs of integers. A complex entry is stored as its real and imaginary integers. Each assignment gives three labels, a square input $Y$ with Gaussian integer entries, and a positive integer weight. Labels may repeat. The checker forms $189T_i(Y)$ from the [biquadratic balancing formula](../qutrit-biquadratic-balance/Result.md#1-polynomial-balance). It uses $3H,3G$ instead of $H,G$ in the quadratic correction, so the scalar factors on the two rank-one parts are $63\operatorname{tr}(YY^*)$ and 189. The formula proves positivity. The checker also verifies Hermiticity, equality of positive traces and the scalar sum by integer arithmetic. Hence the assignment is a scaled mixture of labelled bases.

Add these scaled effects with the indicated weights and group by label. Write $E_i$ for the totals and $t_i=\operatorname{tr}E_i$. The checker proves $t_i>0$. For each label, the second stored integer of its final pair divided by $10^{10}$ gives $\lambda_i>0$. With $\alpha=20687/300000$ the checker clears positive denominators and verifies
$$
 (\alpha-\lambda_i r_i^2)I+\lambda_i P_i-E_i/t_i\succ0
$$
by the three leading principal minors. If a unit vector $w$ is orthogonal to the range of $X_i$, then $\|P_i w\|\le r_i$. Consequently $\langle w,E_iw\rangle<\alpha t_i$. By spectral decomposition,
$\sum_i\operatorname{tr}(A_iE_i)\le\alpha\sum_i t_i\operatorname{tr}A_i$. This is a weighted average over bases after dividing by the positive total mass. One of the bases satisfies the desired inequality. No numerical estimate enters the argument.

## Discovery

The [adversarial-cost search](library.py) takes $s_i=\operatorname{tr}A_i$ with $\sum s_i=6$, using the Bloch representation of each complementary-plane cost. A scalar variable is maximized subject to being at most every tested loss. It therefore searches for the cost choice least favorable to this library. A positive value concerns only the tested library.

* Mode 0 includes the binary assignments anchored at a contact column, polar triples and arbitrary completions at each contact ray with the matching label. For the two remaining distinct labels, the Bloch ball parametrization gives one second-order cone.
* Mode 1 also uses [tilted pairs](../qutrit-biquadratic-balance/Result.md#2-one-polynomial-rule-on-all-triples) with the flag parameter $q_f$, for every third label. Rephase the pair to positive inner product and take the normal to the pair as flag. The normal can have any phase. Each loss has the form $c+b\cos\theta+d\sin\theta$, so the minimum is $c-\sqrt{b^2+d^2}$. The decimal used for the tilt in discovery does not affect the certificate.
* Mode 2 adds arbitrary two-column completions about each assigned polar column. Mode 3 adds further tilt parameters and column gains, with optional binary eigenvector cuts. Modes 2 and 3 are diagnostic.

The [controls](controls.log) include the 17 six-ray atlas records, Two-Trine, the icosahedron, and six rotations of the split flag. They show positive values for mode 0 near the flagged tetrahedron and negative values for mode 1 on all 25 controls. Eight differential-evolution runs searched for a failure of mode 1 with 31,720 candidate evaluations in total. The largest numerical result was about $-0.00450614$ in the [star family](star.log). See the [cyclic](z3.log), [twofold](z2.log), [real](real.log), [small flag perturbations](f.04.log), [larger flag perturbations](f.16.log), [Two-Trine perturbations](t.4.log) and [icosahedral perturbations](i.54.log). These searches do not establish completeness of the library.

[construct.py](construct.py) extracted mixtures from the numerical duals for the controls and the eight final candidates. It rounded ray centers, basis matrices and positive assignments to integers, then searched for suitable multipliers and radii. The [rounding log](round.log) records the floating-point residuals. The actual proof uses the polynomial correction on the integer matrices, so exact membership in the original numerical library is unnecessary.

To repeat discovery use a disposable copy with NumPy, SciPy, Clarabel and the sibling directories for [balancing](../qutrit-biquadratic-balance), [interpolation](../qutrit-two-frame-interpolation) and the [atlas](../qutrit-interpolation-stress). This sequence regenerates the data and overwrites the local certificate. Search trajectories and rounding can vary across platforms.

~~~sh
export PYTHONPATH=../qutrit-biquadratic-balance
python real.py
for k in z3 star real z2 f.16 t.4 f.04 i.54
do
  IT=60 POP=5 python hunt.py "$k" 1 43
done
python construct.py
python3 -IS verify.py proof.gz
~~~
