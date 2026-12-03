# Optimal pair-plane costs and conditional normal costs

Use the normalized contact variables from [the conditional-pair proof](../../free-mass-cover/recovery/conditional-pair/Conditional-pair.md). At visibility \(v\), write \(\alpha=(1-v)/3\). For rays \(i,j\), put \(x=\operatorname{tr}(P_iP_j)\), \(a=\operatorname{tr}(A_iP_j)\) and \(b=\operatorname{tr}(A_jP_i)\). The compressions of \(A_i,A_j\) to their two-ray plane have rank at most one. Their traces are \(a/(1-x)\) and \(b/(1-x)\), and their possible range lines have squared overlap \(x\). Minimizing the two-column cost over orthonormal bases of the plane amounts to minimizing the Rayleigh quotient of their difference. The resulting cost, multiplied by \(1-x\), is
\[
Q_{\mathrm{opt}}=\frac{a+b-\sqrt{(1-x)(a+b)^2+x(a-b)^2}}{2}.
\]
When \(x=1\), the pair sampler has zero mass.

The ordered-pair law is \(3p_i p_j(1-x)/2\). Conditional on its first label \(i\), the mean projector of the normal column is \((I-P_i)/2\). The plane optimization changes only the two column directions within the plane, so this mean normal projector and the expected trace offsets are the same as in the conditional-pair proof. A nonnegative unconditional weight \(h\) and nonnegative conditional weights \(\lambda_i\) add the pair correction
\[
 \frac{\alpha}{2}(\lambda_i s_j+\lambda_j s_i)(1-x)-
 \left(h+\frac{\lambda_i+\lambda_j}{2}\right)Q_{\mathrm{opt}}
\]
before the factor \(3p_i p_j\) for \(i<j\). The conditional normal correction and interpolation loss enter the single-label rows. The verifier combines these inequalities with the same ternary rule and row moments used in the original conditional-pair certificate.

## Certifying the Givens improvement

Put \(u=\sqrt{1-x}\). For \(0\le k,d\le1\) with \(k^2\le2d-d^2\), take the scalar product of the vector \((u(a+b),\sqrt{x}(a-b))\) with the unit vector \((\sqrt{1-k^2x},\pm k\sqrt{x})\). If \(Q_{\mathrm{pol}}=(1-u)(a+b)/2\), this gives
\[
 E_k(u)=\frac{k^2 u}{1+\sqrt{1-k^2+k^2u^2}},\qquad
 Q_{\mathrm{pol}}-Q_{\mathrm{opt}}\ge\frac{x}{2}\big[\pm k(a-b)-E_k(u)(a+b)\big].
\]
The chord inequality \(\sqrt{1-k^2x}\ge1-dx\) also gives \(E_k(u)\le du\).

The verifier uses six rational choices of \(k\). The coefficient \(E_k(u)\) increases with \(u\), since for \(k<1\) the numerator of its derivative after cancellation is proportional to \(1+(1-k^2)/\sqrt{1-k^2+k^2u^2}\). For \(k=1\) it is \(u/(1+u)\). The verifier evaluates a rational upper bound from an upper bound for \(u\) and a lower enclosure of the denominator's radical at that upper bound. It takes the minimum with the original chord bound and \(k\), since \(E_k(u)\le k\).

The two terms in the positive-orientation gain have coefficients \(k-E_k(u)\ge0\) for \(a\) and \(-k-E_k(u)\le0\) for \(b\). For each corner pair, let \([s_l,s_h]\) and \([t_l,t_h]\) enclose the trace cells for the labels. With \(y=a/s_i\) and \(z=b/s_j\), the verifier lowers the \(a\)-favored gain by using \(s_l y,t_h z\), and lowers the \(b\)-favored gain by using \(s_h y,t_l z\). These gain bounds hold at the actual traces of every cell pair used in interpolation. Interpolate the corner inequalities using nonnegative charges and the same weights used to interpolate the potentials. The polar part involving an own-trace product is bilinear only if \(\lambda_i\) is independent of the trace. At each probability endpoint, the difference between \(s_i\lambda_i\) and its trace interpolation is the local trace width times \(\eta(1-\eta)\) times the drop of \(\lambda_i\) across the trace cell. The verifier uses the positive part of that drop and interpolates it in probability, giving a nonnegative bound \(\Delta_i\). In the sum over pairs, the resulting loss is at most
\[
 \frac32\sum_i p_i\Delta_i \sum_{j\ne i}p_j\ell(x_{ij})y_{ij}
 \le \frac14\sum_i p_i\Delta_i ,
\]
because \(\ell(x)=(1-\sqrt{1-x})/2\le1/2\) and \(\sum_jp_j y_{ij}=1/3\). The verifier subtracts \(\Delta_i/4\) in each row before the factor \(p_i\). The weighted average of the certified Givens gains may be subtracted from the interpolated polar cost.

For a rational upper enclosure of \(u\) on an \(x\) interval, the gain is the maximum of homogeneous affine functions of \(y,z\), times \(x/2\). The switch lines through the origin partition the admissible polygon into sectors. The verifier enumerates their vertices. At each vertex \(y,z\) are affine in \(x\), and feasibility is an interval computed with rational arithmetic. Each inequality has the form \(P(x)-(1-\sqrt{1-x})D(x)/2\ge0\). Substitution \(u=\sqrt{1-x}\) yields a polynomial tested in exact Bernstein form. The verifier bisects the \(x\) interval where a sharper upper enclosure of \(u\) is needed. It can also recheck adjacent interpolation-cell pairs using individual trace and probability enclosures when a common enclosure is too wide.

Some profiles sharpen the binary polygon. With \(K=(1-2\alpha)-\alpha s_j/s_i\), binary failure on the pair plane gives \(y\le K-x K^2/(K+z s_j/s_i)\) when the denominator is positive. The same limiting inequality holds for a zero denominator. The identity \(K^2/(K+c)=\max_\theta (2K\theta-(K+c)\theta^2)\), with \(c=z s_j/s_i\), gives the linear facet
\[
 y-x_h\theta^2 z/r_1 \le c_1[1-(2\theta-\theta^2)x],
\]
where \(x_h\ge x\), \(r_1\le s_i/s_j\) and \(c_1\ge K\). The reverse orientation gives the other facet.

For profiles using the ratio split, the binary trace-norm bound \(s_i y+s_j z\le v(s_i+s_j)\sqrt{1-x}\) gives additional facets. On \(y\ge z\), the weighted average \((r y+z)/(1+r)\) increases with \(r=s_i/s_j\). The checker uses the lower bound \(r_1\) for that ratio and rational upper tangents to \(\sqrt{1-x}\) to obtain polygon facets. On \(z\ge y\) it uses the reverse orientation and its lower bound \(r_2\).

For profiles that combine the ratio split and overlap slabs, put \(Y=(a+b)/(s_i+s_j)\), \(D=(a-b)/(s_i+s_j)\), \(h=(s_i-s_j)/(s_i+s_j)\), and \(k_0=1-\alpha\). Pinching \(A_i-\alpha s_i I-(A_j-\alpha s_j I)\) onto the two-ray plane and its normal gives
\[
 \sqrt{u^2Y^2+xD^2}+\big|k_0u^2h-D\big|\le vu^2.
\]
The square root is a 1-Lipschitz function of \(D\). Replacing \(D\) by \(k_0u^2h\) inside it and squaring therefore gives \(Y\le u\sqrt{v^2-xk_0^2h^2}\) for \(u>0\). The inequality extends to \(u=0\) by the individual caps on \(a,b\). The checker uses the algebraic lower bound on \(|h|\) from the trace ranges, the lower endpoint of the \(x\) slab, and the upper tangent \(\sqrt{v^2-w}\le v-w/(2v)\). The result is an improved coefficient for the ratio facets on that slab.

## Retaining the least-trace normal correction

Let \(b\) denote a least-trace label with \(s_b=m\), and put \(q_i=\operatorname{tr}(A_bP_i)\). The conditional normal-column signed cost is \((1/2-\alpha)m-q_i/2\). Binary failure gives
\[
 0\le q_i\le (1-2\alpha)m-\alpha s_i
\]
for \(i\ne b\). For \(i=b\), the same bound holds since \(q_i=0\) and the right side equals \(vm\). The frame identity yields \(\sum_i p_iq_i=m/3\). A profile adds the row contribution
\[
 \lambda_i q_i/2+\rho(m_l/3-q_i),\qquad \rho\ge0,
\]
before the factor \(p_i\). The sum of the terms multiplied by \(\rho\) is nonpositive. For each row the checker uses the interval \(0\le q_i\le (1-2\alpha)m_h-\alpha s_i\), and tests both endpoints. The row polynomial still has bidegree at most \((3,2)\) in probability and trace. This uses the dependence of the normal-column correction on the pivot label.

For profiles using adaptive normal reporting, the sampler reports the normal column using whichever of \(b,i,j\) gives the smallest signed cost. The signed cost for \(i\) is \((1-\alpha)s_i-a/(1-x)\), while the default signed cost is at least \(-\alpha m_h\). The savings multiplied by \(1-x\) are therefore at least \(\max\{0,s_l[y-(1-x)(1-\alpha)]-(1-x)\alpha m_h\}\). A positive lower bound requires \(y-(1-x)(1-\alpha)>0\), so using \(s_l\) is valid. The checker takes the maximum with the corresponding bound for \(j\). The three regions where each candidate bound dominates are specified by affine half-planes in \(y,z\) with bounds affine in \(x\).

## Fixed-profile comparison

The rational profiles for visibility \(707/1000\) on \([53/125,447/1000]\) and \(177/250\) on \([479/1000,491/1000]\) both use the Givens gain. With their coefficients fixed and the gain set to zero, the local pair slack at nodes \((0,0),(0,5)\) and coordinates \(x=2211/2500\), \(y=z=289/2500\) is respectively
\[
 -\frac{103552175357421528751}{390625000000000000000000}
 \quad\text{and}\quad
 -\frac{4870516756125372070491}{25000000000000000000000000}.
\]
The checker accepts both profiles with the gain enabled. The point belongs to the relaxed pair domain of the fixed profiles. This comparison identifies where the gain enters these certificates. Both profiles have \(\rho=0\), so they give no separate visibility increment from the retained least-trace correction. [Exact comparison script](ablation.py)

## Certified pair-and-triple intervals

The merged minimum normalized trace intervals below use the Givens profiles and the fixed ternary rule. Each entry is an exact closed interval.

| Visibility | Certified interval for \(m\) |
| --- | --- |
| \(71/100\) | \([137/250,63/100]\) |
| \(177/250\) | \([361/1000,77/200]\), \([403/1000,411/1000]\), \([479/1000,63/100]\) |
| \(707/1000\) | All preceding intervals, plus \([53/125,447/1000]\) |

The certified profiles available here use \(\rho=0\). The row correction at \(\rho>0\) is implemented and proved above. These interval results leave the standalone pair-and-triple cover partial, and no unrestricted increment is separately attributed to the retained normal term.

## Replay

Run `python3 -IS verify_pair_075.pyz` using the full archive path from any directory. The archive checks the ternary operator positivity and every included rational profile. Each printed band is a verified minimum-trace interval at the reported visibility.
