# Every finite complex qutrit POVM is projectively simulable at 0.705

At visibility \(v=141/200\), the earlier polar bounds cover a minimum normalized cost trace \(m\le 7/20\) and the earlier distinct-report inequalities cover \(m\ge11/20\). Seven rational certificates here cover the entire interval between these cases. The proof uses genuine labeled projective strategies and keeps the same physical costs in every inequality. [Contact reduction](../../../directional-selection/Strict-counterexamples.md) · [Earlier bounds](../../ladder/normalized-polar/Polar-extension.md)

## Conditioning on a selected report

Use \(\sum p_iP_i=I/3\), \(A_iP_i=0\), \(A_i\succeq0\), \(s_i=\operatorname{tr} A_i\), \(\sum p_i s_i=1\). Write \(\alpha=(1-v)/3\), \(k=1/2-\alpha\), \(x=\operatorname{tr}(P_iP_j)\), and \(a_{ij}=\operatorname{tr}(A_iP_j)\). Assume all basis assignments fail. The ordered pair sampler uses mass \(3p_i p_j(1-x)/2\) and the polar basis of the two proposed rays on their plane. The first index has marginal \(p_i\). Conditional on that index, the mean normal-line projector is \((I-P_i)/2\). Indeed \((1-x)N=(1-x)I-P_i-P_j+P_iP_j+P_jP_i\) and \(\sum_j p_jP_j=I/3\). Collinear proposals have zero mass.

Always assign that normal column to a fixed label \(b\) of least trace. Conditional on \(i\), its expected cost after the trace offset is \(k m-a_{bi}/2\le k m\). The two matched columns have total cost before the offsets \(\ell(x)(a_{ij}+a_{ji})/(1-x)\), where \(\ell(x)=(1-\sqrt{1-x})/2\). Consequently the conditional projective surplus is at least
\[
 L_i=\alpha s_i-k m+\tfrac32\sum_jp_j\big[\alpha(1-x)s_j-\ell(x)(a_{ij}+a_{ji})\big].
\]
A separate unconditional lower bound on the same strategy, retaining the exact mean default cost \(vm/3\) after its offset, is
\[
 L=2\alpha-vm/3-3\sum_{i<j}p_i p_j\ell(x)(a_{ij}+a_{ji}).
\]
Under strict failure both these lower bounds and the surplus of the earlier all-distinct ternary mixture are nonpositive. Hence adding \(hL+\sum_i p_i\lambda_i L_i\), with \(h,\lambda_i\ge0\), to that surplus preserves its nonpositive sign. Some profiles need only the unconditional term.

## Exact inequalities checked

The [all-distinct construction](../../fixedframe/paircover/Pair-cover.md) gives the two oriented correction terms \(p_j H_{ij}+p_i H_{ji}\) per unordered pair before multiplication by \(3p_i p_j\). To this add
\[
 \tfrac\alpha2(\lambda_i s_j+\lambda_j s_i)(1-x)
 -\left(h+\tfrac{\lambda_i+\lambda_j}{2}\right)\ell(x)(a_{ij}+a_{ji}).
\]
The single-index terms added before multiplication by \(p_i\) are \(h(2\alpha-vm_h/3)+\lambda_i(\alpha s_i-km_h)\), where \(m_h\) is the upper end of the current minimum-trace interval. This replacement is a lower bound. After bounding the pair expression by four scalar potentials, as in the all-distinct construction, summing the rows gives a strictly positive margin. This contradicts simultaneous failure.

For the pointwise tests put \(y=a_{ij}/s_i\), \(z=a_{ji}/s_j\). In addition to the original individual caps, the binary trace-norm inequality gives \(s_i y+s_j z\le v(s_i+s_j)\sqrt{1-x}\). Together with \(y,z\le1-x\), this implies \(y+z\le(1+r)v\sqrt{1-x}+(1-r)(1-x)\) for a lower bound \(r\) on \(\min(s_i/s_j,s_j/s_i)\) if \(v\sqrt{1-x}\le1-x\). Otherwise \(2(1-x)\) suffices. The checker replaces the square root in the first term by each of four rational affine upper tangents. It also uses the span eigenvalue constraint \(a_{ij}\le K-xK^2/(K+a_{ji})\), with \(K=(1-2\alpha)s_i-\alpha s_j\). This follows because the compression of \(A_i-A_j\) to the two-ray plane has trace \((a_{ij}-a_{ji})/(1-x)\) and determinant \(-a_{ij}a_{ji}/(1-x)\), and binary failure bounds its upper eigenvalue by \(K\). The domain used at a node contains the physical domain of every neighboring cell.

The potentials and the nonnegative \(\lambda_i\) are bilinear in the node coordinates \((p_i,s_i)\). At fixed \(x,y,z\) there is one product that needs care. The own-trace product \(s_i\lambda_i\) carries coefficient \(-\ell(x)y/2\). In each cell the checker verifies that \(\lambda_i\) increases or stays constant in \(s_i\) at both endpoints of \(p_i\). Thus \(s_i\lambda_i\) is convex in \(s_i\) and affine in \(p_i\) for fixed \(s_i\), and replacing it by its interpolated corner values gives an upper bound. With its negative coefficient this gives the required lower bound. All remaining two-label terms are separately affine in each probability and trace. The single-label polynomials have bidegree at most \((3,2)\), including their own-trace products, and are checked directly in tensor Bernstein form.

At each node pair the exact allowed polygon has sides affine in \(x\). Enumerating its vertices and keeping the rational intervals where each is feasible reduces the test to \(P(x)-\ell(x)D(x)\ge0\), with \(\deg P\le3\), \(\deg D\le1\). Substitution \(u=\sqrt{1-x}\) gives degree at most six. The verifier uses an outward rational enclosure of each \(u\) interval, converts the polynomial exactly to Bernstein coefficients and subdivides where necessary. The univariate and row checks therefore include every intermediate real value. The verifier finally merges all certified intervals and checks that they cover \([0,1]\).

Run `python3 -IS verify_conditional_pair.pyz` from any directory using the full path to the archive. It includes all ten rational profiles, the small-minimum calculation and the underlying three-slot positivity check. [Standalone verifier](verify_conditional_pair.pyz)
