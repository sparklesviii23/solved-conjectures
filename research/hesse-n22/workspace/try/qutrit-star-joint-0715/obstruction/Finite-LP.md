# Exact minimizer on the finite pinched pair relaxation

At the type weights, traces, directed-cost caps and \(v=143/200\) specified in the [virtual-measure proof](Obstruction.md), the seven-atom measure is the unique minimizer of a particular finite linear program. Its optimal value lies in
\[
 [-2546304922/10^{12},\,-2546304921/10^{12}].
\]
The domain and choice of objective matter to this statement.

For each of AA, AB and BB take overlap \(x=k/24,\ 0\le k<24\) and the two in-plane fractions \(Y=l/24,Z=t/24,\ 0\le l,t\le24\). Order \(Y\le Z\) on same-type pairs. Retain atoms satisfying the weight-overlap bound, positive-semidefinite pinched binary conditions in both orientations, and the specified pivot-dependent upper limits on the default score. Use the exact Parseval first moments in each type and normalize each pair type. This leaves 10,032 individually admissible atoms. Masses on them are nonnegative. The loss minimized is the fixed Gate 0 mixture, using the larger of the two conditional scores, each evaluated with its stated upper cap for the best fixed normal report, and the larger of the two switched planted scores. This is an explicit surrogate objective on pair measures.

Both maxima at the displayed measure select pivot type A. Keeping those two type-A branches everywhere gives a linear lower support for the surrogate objective, with equality at the proposed minimizer. Let \(c\) denote this linear coefficient vector, \(M\) the seven-row moment matrix, and \(S\) the proposed seven atoms. The verifier checks the primal equations and positivity exactly, then defines \(\lambda=(M_S^\mathsf{T})^{-1}c_S\). The seven basic reduced costs vanish by construction. The checker uses rational outward enclosures of the radicals and propagates them through the exact inverse to prove \(c_j-\lambda^\mathsf{T}M_j>1/500000\) at every other admitted atom. Hence the optimum of the linear lower support is unique. The equality of the maxima at the proposed measure establishes the same uniqueness for the stated max objective.

The finite optimum certifies exactly what this grid and objective recover. The five-ray physicality cut and the common-determinant test independently exclude the minimizer. Neither finite LP optimality nor a negative surrogate value gives a qutrit counterexample. The standalone script embeds the signed-STAR polynomials specialized to the single visibility and uses only the Python standard library.

[Standalone exact LP verifier](verify_dual.py) · [Replay transcript](dual-replay.txt)

## A physical conditional-pair rescue on a neighborhood of the two-type trace pattern

There is also a direct simulation guarantee for a class containing the virtual example's weights and traces. This argument permits all physical overlaps. Suppose a maximum-trace pivot \(i\) has \(r=s_i/m\ge41/5\) and \(c_i\ge4/25\). Suppose labels with \(s_j\le101m/100\) carry total contact weight at least \(43/20\), in the normalization \(\sum c_j=3\). Then binary or conditional pair passes at \(143/200\).

Under binary failure, write \(C=(a+b-\sqrt{(1-x)(a+b)^2+x(a-b)^2})/2\) for the conditional plane loss multiplied by \(1-x\). The radical is at least \(|a-b|\), yielding \(C\le b\le(1-2\alpha)s_j-\alpha s_i\) by the directed binary test. It is also at least \(\sqrt{1-x}(a+b)\). Since \(a+b\le(1-x)(s_i+s_j)\) and \(t^2(1-t)\le4/27\) on \(0\le t\le1\), we have \(C\le2(s_i+s_j)/27\). The self-pair contributes zero. The positive part of the conditional score involving \(\sum_jc_j(1-x_{ij})s_j/2\) is at least \(\alpha m\) after multiplication by \(\alpha\), by Parseval. A minimum-trace default gives at least \((\alpha-1/2)m\), even before its normal credit.

Let \(L\) be the total weight of the low traces and \(\kappa=101/100\). In units of \(m\), the resulting surplus at the maximum-trace pivot is at least
\[
 \alpha r+2\alpha-\tfrac12-
 \tfrac12\big[L((1-2\alpha)\kappa-\alpha r)+(3-L-c_i)4r/27\big].
\]
At \(r=41/5\) the first loss ceiling is below the second, and the difference widens with \(r\). The bound increases with \(L,c_i\), and at their lower endpoints it increases with \(r\). At all three lower endpoints its rational value is \(28283/3600000>0\). This resolves that trace pattern over arbitrary physical geometry by switching to a high-trace pivot. It requires a substantial low-trace weight and a large trace ratio, so it does not cover the unrestricted middle interval. The companion verifier checks the endpoint and all monotonicity signs.
