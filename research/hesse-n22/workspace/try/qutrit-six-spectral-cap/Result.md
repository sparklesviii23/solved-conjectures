# Arbitrary six-contact weights with a spectral bound on costs

**Exact computer-assisted theorem.** Suppose $P_i$ are at most six qutrit rank-one projections, $a_i\ge0$, $\sum_i a_iP_i=I$. Let $A_i\succeq0$, $A_iP_i=0$, $s_i=\operatorname{tr}A_i$. If
\[
                 \lambda_{\max}(A_i)\le\frac{18}{25}s_i
                 \qquad\text{for every }i ,
\]
then there is an orthonormal basis of projections $R_b$ and a labelling $i(b)$ such that
\[
       \sum_{b=1}^3 \operatorname{tr}(A_{i(b)}R_b)
       \le \frac{20687}{300000}\sum_{b=1}^3s_{i(b)} .
\]
The ratio cap is $0.72$ on the larger eigenvalue, equivalent to a cap $0.44$ on the difference of the two plane eigenvalues divided by their sum when that sum is nonzero. The costs can have unequal traces. There is no restriction on the resolving weights or phases. Repeated labels are allowed.

This is the contact inequality at $V=79313/100000>(1+4\cos(\pi/9))/6$. The exact comparison follows from $(3+6V)(6V-3)^2>24$ by monotonicity above $1/2$. This improves on the [simultaneous column consequence](../qutrit-column-trade/Result.md), whose six-contact cap was about $0.581$. This concerns the spectra of the separating costs. It leaves strongly biased six-contact systems and the full qutrit Hesse theorem open.

## Verification

Run the following commands in this folder with Python 3.10+ and the standard library only. The first uses only [replay.py](replay.py) and [the certificate](n6p72.gz).

~~~sh
python3 -IS replay.py n6p72.gz 79313/100000 6 18/25
python3 -IS audit.py n6p72.gz 79313/100000 6
for f in angles verifycap masses contraction
do
  python3 -IS "$f.py" n6p72.gz
done
~~~

[Exact log](n6p72-exact.log) · [negative controls and block counts](n6p72-audit.log) · [spectral term check](n6p72-verifycap.log) · [angles](n6p72-angles.log) · [weights](n6p72-masses.log) · [contractions](n6p72-contraction.log).

## Proof

Use exactly six slots, duplicating one contact at zero weight if needed. Set $u_i=3a_i$. Assume strict loss for every basis assignment at $V$. A zero cost would win by constant assignment. By binary assignments the costs satisfy $s_i\le (3/(1-V)-2)s_j$ for every pair. Use the [six-slot count](../qutrit-support-descent/Result.md#counting-proof) with the [local tests](../qutrit-three-quarters/Result.md), [pooled ternary corrections](../qutrit-aggregate-bases/Result.md) and [residual bounds](../qutrit-residual-compression/Result.md). The only mathematical change is to the three-slot S terms in the triples list. There the positive Gram multiplier $M$ is paired with
\[
            D_i=c\,s_i(I-P_i)-A_i,\qquad c=18/25.
\]
This is positive semidefinite by the spectral hypothesis and $A_iP_i=0$. Thus the new contribution is nonnegative. The quartets, conditional kernels including their diagonals, ordinary capacity terms, signed contractions, binary and ternary tests remain unchanged.

For an individual matrix word with scalar overlap monomial $m$, the substitution in the score at $A_i$ is
\[
 \begin{aligned}
 mI &\longmapsto (2c-1)mI,\\
 m v_a v_b^*&\longmapsto
 m\left[c(G_{ba}-G_{bi}G_{ia})I-v_a v_b^*\right],
 \qquad G_{jk}=v_j^*v_k .
 \end{aligned}
\]
Indeed the trace pairing with the original word and $D_i$ equals the pairing with its substitution and $A_i$. If $a=i$ or $b=i$ the pairing is zero. This also applies to the Hermitian parts of words. The checker clears the additional denominator 25. [verifycap.py](verifycap.py) evaluates the two sides in a finite field at stereographically parametrized columns, for every terminal and cost position.

In units of $\sum_i u_i s_i/9$, the positive target minus both residual charges is exactly
\[
 \frac{299475468427733005264623596897}{58826027810503650181120000000}>0 .
\]
The checker verifies 4,757 positive definite Gram matrices by integer elimination. The summed nonnegative tests plus a strictly positive target cannot vanish after the permitted corrections, contradicting strict loss.

## Discovery

**Floating only.** [The contraction model](cap.py) uses the [unit-ray orbit calculation](../qutrit-six-orbit/Result.md). At degrees 3,8,6,4 the [0.50 control](c.5.log) was positive and [0.55](c.55.log), [0.65](c.65.log) and [0.80](c.8.log) missed. At 4,10,8,6 the estimates were positive at [0.68](high68.log) and [0.74](high74.log) and missed at [0.82](high82.log). The [separate triple and quartet solver](fitcap.py) missed at [0.78](proof78.log) and produced the [0.72 candidate](n6p72.log) checked above. A nonpositive estimate does not give infeasibility. The [single marked spectral axis](../qutrit-six-spectral-axis/Result.md) is a separate negative experiment.

Replay with NumPy and SciPy and the earlier solver folders, using the macOS compilation command below. The numerical fit can vary. The expansion commands write to fresh names.

~~~sh
export PYTHONPATH="../qutrit-support-descent:../qutrit-conditional-harmonics:../qutrit-aggregate-bases:../qutrit-beyond755:../qutrit-four-kernels:../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands"
export DYLIB=../qutrit-anchor-weights/scatter.dylib
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o "$DYLIB"
export CONTACTS=6
export PYTHONPATH=../qutrit-six-orbit:$PYTHONPATH
for u in .65 .55 .5 .8
do
  CAP=$u python cap.py 3 8 6 4
done
CAP=.68 IT=52 python cap.py 4 10 8 6
CAP=.82 IT=52 python cap.py 4 10 8 6
CAP=.74 IT=46 python cap.py 4 10 8 6
CAP=.78 IT=57 TOL=2e-7 python fitcap.py
CAP=.72 IT=60 TOL=1e-7 SAVE=trial python fitcap.py 10 8 6
python ../qutrit-support-descent/pack.py trial.npz trial.raw.gz 4 0 .79313 .4 10 8 6
python3 -IS ../qutrit-support-descent/export.py trial.raw.gz trial.expanded.gz
python3 -IS setcap.py trial.expanded.gz trial.gz .72
python3 -IS replay.py trial.gz 79313/100000 6 18/25
~~~

The [additional certificates](Extensions.md) raise this sufficient ratio to 0.75 for six contacts and establish 0.62 for seven contacts.

The [eight-contact extension](Eight.md) gives ratio 0.54. A [weighted mean condition](../qutrit-six-average-spectrum/Result.md) also allows individual rank-one costs.
