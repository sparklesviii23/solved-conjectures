# Matrix-metric transport on the exact two-pair frame

At visibility \(3/4\), the one-step matrix-metric formula with isotropic coefficient \(\eta=1/5\) and power \(1\) gives
\[
\min_{T,i}\lambda_{\min}(F_{iT}/m_T)>1/125=0.008
\]
on the exact archived two-pair frame. On this frame, every scalar per-triple polar–isotropic mixture followed by the unweighted minimum-norm correction fails. [Matrix-metric replay](verify_metric.py) · [Two-pair scalar obstruction](../explicit/Closed-form-F.md#exact-obstruction-to-independent-coefficients-on-the-two-pair-frame)

Write \(Q_i=(4/5)P_i^{\rm polar}+I/15\) within each triple, so \(G_i=Q_i^{-1}=15I+(15/13-15)P_i^{\rm polar}\). On the space \(\mathcal S_T\) of traceless Hermitian triples with zero sum, let \(\Pi_T\) be the orthogonal projection and \(B_T H=\Pi_T((G_iH_iG_i)_{i\in T})\). The formula gives \(X_T=Q_T+B_T^{-1}\Pi_T(Y|_T)\), where the pinned potential \(Y\) is chosen to meet the label marginals. This is the block inverse used by the [numerical formula](transport.py). The spectrum of \(B_T\) lies in \([1,225]\). The global potential operator on the eight unpinned labels consequently dominates \(L_{\rm pin}/225\) as a quadratic form, where \(L=I-M/3\) is the scalar co-occurrence Laplacian. The inverse of the global operator has norm at most \(225\|L_{\rm pin}^{-1}\|\).

The replay centers the true polar projectors using Hermitian square-root proposals with 32 decimal places and rational residual bounds. The projector enclosure is in Frobenius norm. It imposes the trace and triple equalities exactly on the rational slot proposals \(X^0\), pins the last potential of \(Y^0\) to zero and evaluates both residuals. Let \(r\) bound the Frobenius norm of the projected stationarity residual on any triple, and let \(s\) bound the label marginal residual in Frobenius norm. The true local correction at \(Y^0\) differs from \(X^0-Q\) by at most \(r\). The pinned global residual at \(Y^0\) therefore has norm at most \(\sqrt8(s+r)\), since the triple masses covering each label sum to one. The actual normalized slot differs from its center by at most
\[
r+225\|L_{\rm pin}^{-1}\|\sqrt8(s+r).
\]
The replay bounds this error by \(1/10000\) and verifies a PSD floor of \(1/125\) after including the error. The center and mass enclosures use the same archived Newton contraction and determinant perturbation estimates as the [scalar obstruction](../explicit/Closed-form-F.md#exact-obstruction-to-independent-coefficients-on-the-two-pair-frame).

~~~sh
python3 -IS -B try/qutrit-partition-lemma/metric/verify_metric.py
~~~

The [compressed data](metric-certificate.json.gz) records rounded potential matrices, local slots and square roots. The [proposal generator](build_metric.py) uses numerical linear algebra. The replay checks its proposals with rational arithmetic and outward-rounded square roots.
