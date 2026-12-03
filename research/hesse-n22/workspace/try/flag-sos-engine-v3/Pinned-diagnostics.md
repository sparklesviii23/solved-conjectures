# Independent-draw diagnostics

The production box axes are \(m_c=3E_\pi[p]\), \(m_{s2}=E_\pi[s^2]\), \(\bar q=E_\pi[q]\), and \(m_1=3E_\pi[ps]\), with \(\pi_i=p_i=c_i/3\), \(s_i=\operatorname{tr}A_i\), and \(q_i=\operatorname{tr}(A_i^2)\) after normalization to \(E_\pi[s]=1\). Thus \(\bar q\) is the mean of an unnormalized purity. Its domain is \([1/2,(R+1)^2/(4R)]\), since \(s^2/2\le q\le s^2\) and \(E_\pi[s^2]\le (R+1)^2/(4R)\). The latter bound follows by averaging the secant on \([\min s,R\min s]\) and maximizing over \(\min s\). The lower endpoint for \(m_1\) is the rational v2 Cauchy–Schwarz and trace-ratio bound \(4r/[3(1+r)^2]\), where \(r\) is the code's rational upper bound on \(\sqrt R\).

The four McCormick inequalities bound each represented disjoint cross product. Self-products use the secant and a \(2\times2\) PSD block. A degenerate interval yields exact affine equalities. The production model includes every already represented cross product of a branched coordinate with any disjoint one- or two-label mean. The larger diagnostic also introduces the currently absent cross-moment variables and checks every cross product with the one-label means. Those extra coordinates can be filled by the products of their factors and do not impose extra restrictions on the original variables unless a represented product is tightened.

## Pinned probes

There were 302 numerical probes in 17.83 seconds on the original run, including the two historical triples. For each visibility and mode the grid tests 18 four-axis points and two three-axis points. Polynomial-free removes both 7B failure rows and 7A. The 7A mode retains 7A and removes both 7B failure rows. Both retain the common v2 structural moment cone. 

| Visibility | Polynomial-free numerical feasible | With 7A | Full |
| ---: | ---: | ---: | ---: |
| .65 | 0/20 | 0/20 | 0/20 |
| .675 | 5/20 | 3/20 | 3/20 |
| .70 | 5/20 | 5/20 | 5/20 |
| .72 | 5/20 | 5/20 | 5/20 |
| .75 | 5/20 | 5/20 | 5/20 |

All 20 negative points at \(v=13/20\) have strictly positive rational dual margins in every mode, replayed by `certify_pin_grid.py`. Exact full-mode grid primals are retained at (27/40,7/10,18/25,3/4), and also pass the weaker modes. The point \((2/5,21/20,3/5,2/5)\) has exact full-model completions at the latter three visibilities. At (27/40) the exact grid completion pins its first three coordinates. The grid covers a finite sample of points.

At (0.670399) and (0.75), the old v2 vectors violate the new three-axis pinned rows at their own first moments, including the purity self-product row by roughly .9046 and 1.5020, respectively. The same scalar triples nevertheless admit different exact feasible completions. The original residuals are in `pinned_results.json`, and the replacement primals are in `fake_pin_full_670399_1000000.json` and `fake_pin_full_3_4.json`.

At the exact-grid point \((2/5,21/20,3/5,2/5)\) near \(v=.75\), the original numerical solve still had defects of approximately 4.07105 for the independent self-product of (qs), .01809 for the independent self-product of anisotropy, and .01705 for the product of anisotropy with the two-label (x^2) average. The expanded model pins all three means and \(\rho=3E[xa]\), enforcing the products across all represented one-label quantities. A different exact primal still passes at (3/4) with 896 moments, 572 equalities and 3362 PSD blocks. Its pins are in `extended_pinned_summary.json`.

The first law-pinned completions violated a further pointwise geometric bound. Since \(A_i\) and \(A_j\) have nonzero eigenvalues \((s_i\pm g_i)/2\) and \((s_j\pm g_j)/2\), the von Neumann trace inequality gives \(2\operatorname{tr}(A_iA_j)\le s_i s_j+g_i g_j\). At \(3/4\), the residual of the \(s_i^2\)-weighted inequality was exactly \(-17383784635263086585403/21812352005000000000000\). Adding all 14 represented nonnegative localizers after exact one-body substitutions excluded those original points. The same marginal laws still admit new exact completions at \(671/1000\) and \(3/4\). Those completions also satisfy the independent audit of the supported two-label trace-word bounds.

The first spectral completions also failed a cost-orientation identity. On \(Q_j=I-P_j\), Cayley–Hamilton gives \(A_j^2=s_jA_j-(s_j^2-q_j)Q_j/2\), and hence \(e_{ij}=s_j a_{ij}-(s_j^2-q_j)(1-x_{ij})/2\). After weighting the identity by \(s_i\), the residual at \(3/4\) was \(1006349511826259643513/13209800000000000000000\). The optional contact model enforces three represented localizations of the identity and 68 scalar inequalities that use the endpoint eigenvalues of \(A_j\) on \(Q_j\), alongside the 14 trace-overlap inequalities. The same laws still have exact completions at \(671/1000\) and \(3/4\), saved as `contact_spectral_pin_full_671_1000.json` and `contact_spectral_pin_full_3_4.json`.

## Physical replay and optional trace ratio box

The 200 contacts each have a containing rational box. The replay evaluates the branch moments by an independent rational contraction of the archived atom arrays. Two rare-label fixtures require visibilities .9999 and .999999 for their physical trace ratios to lie in the failure-derived global domain. The normal isotropic Hesse case at (793129/10^6) passes every v2 and v3 row at the replay tolerance.

The optional switched-column branch uses \(M=\max s/\min s\), matching the minimum-trace normalization in the derivation. `switched_envelope.py` provides both exact pointwise affine upper pieces. Its SDP extension averages the pieces using Parseval, with linear lifted coordinates for the rescaled mean trace and minimum-trace purity. The main tree and its portable verifier use the four-axis domain above.
