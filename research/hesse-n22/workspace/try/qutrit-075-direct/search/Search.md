# Nine-contact adversarial search at visibility 3/4

The numerical search evaluated 8,266 nine-contact frames across ten runs. In 6,651 of the tabulated evaluations the optimizer returned costs in the requested scalar region, with $m>0.1953$, $0.04474984<e_i<23/48$ for all $i$, and trace-weighted mean anisotropy above $77/2423$. The totals count repeated seed geometries. The geometries include complex Gaussian Parseval frames, Hesse, small and large deformations, two-block Fourier frames with varying axial leakage, and a random ensemble near a qubit frame plus a line. Selected prior nine-ray search geometries are included as local seeds.

There were 311 evaluations with positive volume-polar excess cost. Every one had negative excess cost under the optimized conditional pair with a fixed normal report. The least favorable B2 excess among those evaluations was approximately −0.07703757344. No simultaneous portfolio failure was observed. The figures below describe the sampled objective values. Exact replay of selected frames is handled by the separate rational verifier.

## Scored quantities

The complex arrays in each candidate file store real and imaginary parts in pairs. `frame[i]` is column $i$ of a three-by-nine Parseval frame, written as a row. Its squared norm is $c_i$, and its normalized outer product is $P_i$. `cost[i]` is $A_i$, with trace $s_i$ and $\sum_i c_i s_i=3$.

- **B1.** For every three-label set $S$ take the weighted polar factor of the normalized frame columns on $S$. The squared steering weights $z(c_i)$ are the nine-contact $7577/10000$ profile from the archived pole proof. The unconditioned probability of $S$ is $\det(G_S)\prod_{i\in S}c_i$. Writing $K_i$ for the conditional directional operator on $P_i^\perp$, the excess over the allowed cost is $\sum_i c_i\operatorname{Tr}(A_iK_i)-1/4$.
- **B2.** Write $d_{ij}=1-\operatorname{Tr}(P_iP_j)$, $N_{ij}$ for the normal projector, $a=\operatorname{Tr}(A_iP_j)$, and $b=\operatorname{Tr}(A_jP_i)$. The optimized plane cost times $d_{ij}$ is $Q=(a+b-\sqrt{d_{ij}(a+b)^2+(1-d_{ij})(a-b)^2})/2$. For each pivot $i$ and fixed normal report $r$, the signed conditional cost is
  $$
    \sum_{j:\,d_{ij}>0}\frac{c_j}{2}\left[Q-\frac{d_{ij}(s_i+s_j)}{12}
       +d_{ij}\left(\operatorname{Tr}(A_rN_{ij})-\frac{s_r}{12}\right)\right].
  $$
  The minimum over pivots and fixed reports is the main B2 score. Keeping the actual normal costs includes the $-\operatorname{Tr}(A_rP_i)/2$ correction in their conditional mean. The stronger adaptive test chooses the normal report separately for each pair. The pointwise test also chooses the best pair without its conditional averaging, and the independent binary test uses the negative eigenspace of the difference of two signed costs.
- **B3.** For an axial line $f$, the objective is $J(f)-(1-(3/4)/h_3)/2$, where $J(f)=\sum_i c_i\operatorname{Tr}(P_iP_f)\operatorname{Tr}(A_iP_f)$ and $h_3=(1+\sqrt{2/3})/(4-2\sqrt{2/3})$. The threshold is approximately $0.01135192126215$. The search minimizes $J$ from multiple starting axes. A retained axis with $J$ below threshold can be used as a witness. A numerical minimum above threshold gives no exclusion over every axis.
- **B4.** The conditioned pure-pole theorem can pass only if the selected subset has all smaller eigenvalue fractions at most $e_*=(4/\sqrt{21}-3/4)/(1+8/\sqrt{21})$, since the frame condition ratio is at most one. The main runs impose $e_i\ge0.045>e_*$ for every label. The heterogeneous runs allow one specified label below this floor. Its top-cost orthogonal plane alone cannot supply a positive definite auxiliary subframe, so the same subset rule cannot pass a tuple in those runs.

Negative signed margins give a passing branch. The objective for the main portfolio is the minimum of B1, fixed-default B2 and the B3 margin. B4 is enforced through the spectral floor. For a fixed frame the costs are represented by traces and Pauli coordinates on the contact complements. The pair radicals and the spectral floor are second-order cones. Block axes and independent binary bases, when enabled, enter as linear cuts. The outer search perturbs and reorthonormalizes frames, and samples new ones between perturbations.

## Best observed candidates

| Candidate | Trials in run | Search branches | Observed objective | B1 excess | Fixed B2 excess | Axial $J$ |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| `belt.json` | 1,000 | Main portfolio, additional nearly reducible frames | −0.0100020672 | −0.0100020657 | −0.0100020431 | 0.0013498541 |
| `portfolio.json` | 1,400 | Main portfolio | −0.0101368953 | −0.0101368941 | −0.0101368563 | 0.0012150260 |
| `portfolio_heterogeneous.json` | 900 | Main portfolio, one lower-secondary exception | −0.0086258026 | −0.0086257958 | −0.0086257439 | 0.0027261187 |
| `fixed.json` | 1,200 | B1 and fixed B2, with B4 spectral floor | −0.0056740834 | −0.0056740834 | −0.0056740496 | 0.0000699415 |
| `polar.json` | 600 | B1 with B4 spectral floor | +0.0649152953 | +0.0649152953 | −0.5343374652 | 0.0000007949 |

The first row has $m\approx0.3704700450$ and secondary spectral fractions ranging approximately from 0.0450000047 to 0.294189. Adaptive normal reporting gives a B2 margin of approximately $-0.0910119988$ on that tuple. Its near-axial geometry gives a second available witness.

## Numerical reproduction

`adversarial.py` requires NumPy, SciPy and Clarabel for search. The `*.trials.json.gz` files contain the finite numerical branch scores. The main and nearly-reducible runs can be reproduced from this directory with

```sh
python3 -B adversarial.py --mode fixed --block --trials 1400 --rounds 14 \
  --walk-min -3.5 --walk-max -0.25 --seed 5375 --out replay_portfolio.json \
  --start fixed.json adaptive.json full.json polar.json archived_seed_frames.json
python3 -B adversarial.py --mode fixed --block --belt --trials 1000 --rounds 12 \
  --walk-min -3 --walk-max -0.2 --seed 9375 --out replay_belt.json \
  --start portfolio.json fixed.json polar.json
```

An independent numerical replay of both the two-dimensional compressed signed-cost eigenvalue and the axial witness agreed with their recorded values for the retained main, near-reducible, heterogeneous, polar-only, and stronger pointwise candidates.
