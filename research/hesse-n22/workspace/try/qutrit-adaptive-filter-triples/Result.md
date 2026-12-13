# Residual redistribution at six contacts

**Exact reduction at \(V=79313/100000\).** In a strict six-contact separator, replace the three unobserved effects by a common congruence, then allocate the remaining operator freely to one or two of the three observed labels. The inequality below follows from the arbitrary-rank [four-outcome](../qutrit-four-outcomes-830/Result.md) and [five-outcome](../qutrit-five-outcome-796/Result.md) theorems. Sixteen local neighborhoods are excluded by explicit rational witnesses. The unrestricted six-contact theorem remains open.

## A necessary family of inequalities

Let \(\alpha=(1-V)/3\), \(\sum_i a_iP_i=I\) with rank-one \(P_i=[q_i]\), \(A_i\succeq0,\ A_iP_i=0,\ s_i=\operatorname{tr} A_i\). Suppose every labeled basis has strictly positive shifted loss at visibility \(V\). The binary ordered test
\[
  A_i-A_j-\alpha s_i I+(V+\alpha)s_j I\succeq0
\]
on \(q_i\) gives \(s_j\ge s_i/K\) for \(K=1/\alpha-2\). All prices are positive, since a zero cost gives a zero constant assignment.

For any three selected labels \(J\), put \(R=I-\sum_{i\in J}a_iP_i\). Choose \(i,j,k\in J\) with repetitions allowed. Put \(W=83/100\) if \(i=j\), and \(W=199/250\) otherwise. Write \(\gamma=(W-V)/(3W)\), \(C_i=A_i-\gamma s_iI\), and \(m=s_k/K\). Choose any matrix \(T\), scalar \(\theta>0\), and positive semidefinite \(F,G\) such that
\[
 \|T-I\|_{\rm op}\le\sqrt\gamma,\qquad
 F+G=I-\theta TRT^*.
\]
Then a strict separator must satisfy, for **every** complex \(b\),
\[
 \operatorname{tr}(C_i F)+\operatorname{tr}(C_j G)
   +\theta m\,\operatorname{tr}(R H_b)>0,\qquad
 H_b=(T-bI)^*(T-bI)-\gamma T^*T.                         \tag{1}
\]

Indeed, give the absent labels \(\ell\) the effects \(\theta a_\ell TP_\ell T^*\). Give \(F,G\) to \(i,j\), adding them if \(i=j\). This is a POVM of at most four or five outcomes. Its simulation at \(W\) has strictly positive shifted loss. Dividing by \(W\) gives the sum of the costs \(A_\ell-\gamma s_\ell I\) against the new raw effects.

For an absent label with unit contact \(q\), use \(0\preceq A_\ell\preceq s_\ell(I-[q])\). Before the factor \(\theta a_\ell\), its contribution is at most
\[
 s_\ell\left((1-\gamma)\|Tq\|^2-|\langle q,Tq\rangle|^2\right).
\]
The bracket is bounded above by \(\langle q,H_b q\rangle\) for any \(b\), by completing a square. At \(b=1-\gamma\) this upper bound is nonpositive because \(H_b=(1-\gamma)((T-I)^*(T-I)-\gamma I)\). Replace \(s_\ell\) by its lower bound \(m\) before using any other \(b\). Summing proves (1). When \(\operatorname{tr}R>0\) the optimal \(b\) for this bound is \(\operatorname{tr}(TR)/\operatorname{tr}R\).

For fixed \(T,\theta\) let \(S=I-\theta TRT^*\). The best split has
\[
  F=\sqrt S\,\Pi_- (\sqrt S(C_i-C_j)\sqrt S)\sqrt S,\quad G=S-F
\]
where \(\Pi_-\) is the spectral projection onto negative eigenvalues. In fact every \(0\preceq F\preceq S\) has the form \(\sqrt S D\sqrt S\), \(0\preceq D\preceq I\), by restricting to the support of \(S\). The optimal choice follows by diagonalizing the middle matrix. The proof of (1) allows any split.

## Rational balls

[cuts.json](cuts.json) stores rational centers \((R_0,A_{0,0},A_{1,0},A_{2,0})\) and witnesses in units of \(10^{-11}\). Real and imaginary entries are stored successively in row-major order. Each certificate excludes **all** contact tuples within operator norm \(\delta=10^{-8}\) of the center in each of the four matrices. The three selected prices are normalized to sum to one during the numerical search. The exclusion also applies after a common positive scaling of the costs to reach a ball.

The verifier uses the six-dimensional realification of each complex matrix. It checks the norm condition on \(T-I\), \(0<\theta\le2\), \(F\succeq0\), and \(G_0=I-\theta TR_0T^*-F\succ8\delta I\). Thus \(G=I-\theta TRT^*-F\) remains positive, since \(\|T\|<2\). Also \(\|C_{j,0}\|\le2,\ 0\le m_0\le1,\ \|H_b\|\le16\). All these tests use exact rational elimination.

For any physical tuple in the ball, the operator change of each shifted cost is at most \(2\delta\), and \(|m-m_0|\le\delta\). Using \(\operatorname{tr}(F+G)\le3,\ \operatorname{tr} R\le3\), the changes from the costs, second summand's effect, price and residual in (1) are bounded above respectively by \(6\delta,48\delta,96\delta,96\delta\). The verifier adds \(256\delta\) to the central value and still obtains a strict upper bound of \(-3/50000\) in all sixteen cases. This contradicts (1).

Run the two standard-library commands from this directory.

~~~sh
python3 -IS cert.py
python3 -IS locate.py
~~~

[The first](cert.log) verifies the exclusion. [The second](locate.log) reads the selected binary64 data in rows.npz as exact binary rationals. It encloses the scalar square roots and reconstructs the ambient matrices by outward integer intervals. Both maximum row and column sums of each realified error are below \(\delta\). Membership in a ball does not assert that a sampled geometry extends to a valid six-contact frame.

## Numerical development

The initial tests used partial deletion and merging. For deleted masses \(0\le d_\ell\le a_\ell\) take \(L=(I-\sum d_\ell P_\ell)^{-1/2}\). Merge the retained parts of the deleted labels into one receiver after applying \(L\). The norm of the deleted operator is at most 0.1295 for a single deletion or 0.3868 for a double deletion. The positive definite \(L\) can be scaled to \(T=2L/(\lambda_{\min}L+\lambda_{\max}L)\), absorbing the inverse square of this scale into \(\theta\). The resulting deviation from identity is at most \((1-\sqrt{1-d})/(1+\sqrt{1-d})\) at norm cap \(d\), which is at most \(\sqrt{\gamma}\). Thus this is a special case of the reduction. The unscaled formula uses \(b=\operatorname{tr}(LR)/\operatorname{tr}R\).

The numerical screens also used the [weight floors](../qutrit-six-filter-cuts/Result.md), [heavy cutoff](../qutrit-horizontal-sparsification/Result.md), and [second moment](../qutrit-six-weight-moment/Result.md). On [the earlier eight failed costs](test.log) five failed the shape screens and two further ones failed a partial deletion inequality. Refitting the [quadratic pair score](../qutrit-triple-cost-pairs/Result.md) for [100 rounds](full.log) gave final finite margin 0.00139592. Two of 413 evaluated active and fresh rows were still negative. On [a new sample](rows.log), 2,050 of 2,243 rows met the shape screens, 1,592 were evaluated, and sixteen were negative. The minimum score was about −0.006197. The remaining rows do not supply a bound. [Unrotated optimal splits](resplit.log) excluded nine of the sixteen negative costs numerically. [Tilted filters](tilted.log) excluded the other seven. The exact result above covers those cost neighborhoods. [Changing the costs again](../qutrit-tilted-residual-oracle/Result.md) is a separate experiment.

With NumPy, SciPy and Clarabel, use a separate copy to regenerate the numerical searches.

~~~sh
export PYTHONPATH=../qutrit-triple-cost-continuum:../qutrit-triple-cost-pairs:../qutrit-pure-quadratic-envelope:../qutrit-matrix-outliers:../qutrit-matrix-distinct-six:../qutrit-matrix-game-six:../qutrit-pure-anchor-envelope:../qutrit-anchor-game:../qutrit-coherent-anchor:../qutrit-six-adaptive-library
python restrictions.py
python trainf.py ../qutrit-triple-cost-pairs/richer full 3 3 3 3 1 0 8 100 28431 .00000005
python stressf.py full rows 18641 11 10 2
python resplit.py
python tilted.py
python savecuts.py
~~~
