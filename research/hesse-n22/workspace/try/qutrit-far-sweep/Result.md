# Away from designs — 7–9 qutrit rays under arbitrary positive filtering

**Floating-point search only.** At the Hesse visibility, the two determinant averages together fail 44 times on 630,000 frame–spectrum pairs. All 44 occur near a separate flag and with the smallest eigenvalue very small compared with the middle one. The [analytic projection test](../qutrit-ellipsoid/Result.md) covers these spectra. The strongest single triple passes in all 630,000 trials.

This diagnoses sufficient tests for positive rank-one scores. It does not evaluate arbitrary Hermitian witnesses.

## Scope of the sweep

For each of 7, 8 and 9 positive rays, sample 300 frames in each of seven families. The families are complex Gaussian, real Gaussian, log-rescaled rows, noisy flag plus plane, noisy random clusters, noisy coordinate axes and perturbed subsets of phased SICs. Each matrix is orthogonalized by QR and the rows normalized, retaining squared row norms divided by three as the probabilities. Some instances are rotated to vary alignment with the filter. With $P_i$ the resulting projectors we have $\sum p_iP_i=I/3$.

Use all 100 combinations of
$$
 t\in\{1,.9,.7,.5,.3,.15,.06,.02,.005,.0002\},\quad
 r\in\{.005,.05,.087,.13,.2,.35,.55,.75,.9,1\}
$$
as eigenvalue ratios in $\sigma=\operatorname{diag}(1,t,tr)/(1+t+tr)$. Here $tr=t\cdot r$. The rank-one scores are $W_i=\sigma P_i\sigma/\operatorname{tr}(\sigma P_i)$. A filter-independent control is the [earlier six-frame scan](../qutrit-filtered-polar/wide.log) with varying alignments on selected spectra. The present scan varies the rays themselves.

## Quantities and failure counts

Use [the selection test](../qutrit-sic-filter/Result.md) with $R$ the spectral noisy upper bound computed at each spectrum by floating-point optimization of the three edge conditions. For $S$ the sum of three projectors, $D=\det S$, $L=\operatorname{tr}(\sigma S)$, write
$$
 H=\sigma^{-1}/\operatorname{tr}\sigma^{-1},\quad b=(1-R)/(1-\operatorname{tr}\sigma^2),\quad K=(1-\operatorname{tr}H^2)\sqrt R,
$$
$$
 A=((3-\operatorname{tr}(HS))/2-bL)^2-\operatorname{tr}(H^2\operatorname{adj} S).
$$
Let $E=K\sqrt{LD}-A$, $N=K^2LD-A^2$ and $\langle X\rangle=\mathbb E(DX)/\mathbb ED$. The plane test is $((\sigma_1+\sigma_2)^2-2(1-\sqrt{8/9})\sigma_1\sigma_2-R)/(1-\operatorname{tr}\sigma^2)$ in spectral coordinates. Each row is a sufficient condition when nonnegative. Taking a maximum combines alternatives by sign. The margins for different rows are in different units.

Count failures below $-10^{-8}$. The large-defect range below is $\nu\ge .02$ for $\nu=\mathbb E(\operatorname{tr}P_iP_j)^2-1/6$.

| Test | All 630,000 | Large defect, 584,000 | Large defect and $r\ge .087$, 467,200 |
|---|---:|---:|---:|
| Direct $\langle E\rangle$ | 775 | 44 | 0 |
| Square $\langle N\rangle$ | 167,463 | 151,309 | 35,159 |
| Divided square $\langle N/L\rangle$ | 188,140 | 161,949 | 45,879 |
| Direct or square | 44 | 44 | 0 |
| Direct or square or plane | 0 | 0 | 0 |
| Best independent triple $E$ | 0 | 0 | 0 |

The 44 failures of both averages occur for $.09323<\nu<.09975$. There are 37 at $r=.005$ and seven at $r=.05$. All have family code 3 (a perturbed flag plus a plane). At large defect with $r\ge .087$ the minima of the direct average on 7, 8 and 9 rays were respectively .027781, .026452 and .006328, rounded. The individual best triple has minimum .051886 in this range. See the [defect strata](strata.csv), [failed averages](failed_means.csv), [run](sweep.log) and [independent replay](audit.log).

## Replay

Python with NumPy and SciPy suffices. The seed is fixed. QR choices, geometry near rank deficiency and optimized edge bounds can differ across platforms. The sweep writes a local raw.npz table, compact summaries and the worst examples. Run in a disposable copy to retain the archived examples unchanged.

~~~sh
python3 audit.py
OPENBLAS_NUM_THREADS=1 python3 -u sweep.py 300
python3 audit.py
(cd ../qutrit-filtered-polar && python3 wide.py)
~~~

The first audit only needs the stored worst examples. It recomputes minors directly from principal submatrices and checks the polar score by SVD. The second audit also summarizes the new full table. Squared tests can fail even when the direct test has slack. A negative mean does not imply failure of the best basis.
