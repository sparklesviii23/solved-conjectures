# Direct qutrit simulations for all ten flagged examples

**Exact certificate.** Each of the ten rounded and exactly whitened POVMs in [frames.json](../qutrit-flag-leakage/frames.json) admits projective simulation at visibility $u=163/200=.815$. These are the ten geometries extracted from the [failed filter averages](../qutrit-far-sweep/failed_means.csv) after rounding and whitening. No assumption of exact reducibility or contact complementarity enters this calculation. A relative neighborhood of every example admits visibility $v=.79313>v_H$.

## 1. Replay

Use Python 3.10+ without optimization. Only [the checker](verify.py), [the integer strategies](strategies.json) and the input file above are required.

~~~sh
python3 -IS verify.py
~~~

The [proof log](proof.log) checks 2,058 effects on 686 triples across ten frames, plus 30 negative controls. The finite computations are integral or rational. The corrections below are formulas applied to the exact targets.

## 2. Positive ternary effects

A scaled triple of positive matrices of equal trace $w$ summing to $wI_3$ is a mixture of labelled orthonormal bases with total probability $w$. For clarity, divide by $w>0$. If all three effects have ranks at least two, their spaces of supported traceless Hermitian perturbations have total dimension at least nine. The traceless Hermitian target has dimension eight, so there is a nonzero perturbation preserving the sum and the three traces. Both signs are feasible for small magnitudes. Hence each extreme triple has a rank-one effect, which is a projector by trace one. The other two are complementary positive contractions on its orthogonal plane, each of trace one. Diagonalizing them gives a mixture of the two assignments in that basis. Compact convexity proves the assertion.

## 3. Exact target and error bounds

Take the stored input columns divided by $10^9$ as $z_i$ and put $S=\sum z_i z_i^*$. The target POVM is
$$
 E_i=S^{-1/2}z_i z_i^* S^{-1/2}.
$$
The checker verifies $\|S-I\|_F<d=3\cdot10^{-9}$. Scalar comparisons give $\|S^{-1/2}-I\|_{\rm op}\le d$ and $\|z_i\|^2\le 1+d$. Thus $\|E_i-z_i z_i^*\|_{\rm op}\le(1+d)(2d+d^2)<7\cdot10^{-9}$. The depolarizing map $D_u$ contracts operator norm on Hermitian matrices by positivity and unitality.

For each unordered triple $J$ the data give a scalar $w$ and two traceless Hermitian matrices in the basis of diagonal differences against the last coordinate followed by real and imaginary parts of the three upper off-diagonals. All entries use scale $10^{11}$. Use $wI$ plus these matrices for the first two effects and $wI$ minus both matrices for the last, obtaining $R_{J,i}$. They have equal trace and sum to $3wI$. The checker verifies a strict eigenvalue floor of $8\cdot10^{-9}$ for 7 and 8 labels and $4\cdot10^{-9}$ for 9 by leading principal minors after subtracting the floor.

The residuals relative to $D_u(z_i z_i^*)$ have Frobenius norm below $2\cdot10^{-9}$ by direct calculation. Hence
$$
 \Delta_i=D_u(E_i)-\sum_{J\ni i} R_{J,i},\qquad \|\Delta_i\|_{\rm op}\le\epsilon=9\cdot10^{-9}.
$$

## 4. Correcting all label marginals exactly

Put $d_i=\operatorname{tr}\Delta_i/3$ and $X_i=\Delta_i-d_iI$. Their bounds are $|d_i|\le\epsilon$, $\|X_i\|\le2\epsilon$ and $\sum X_i=0$ since both totals are scalar. For $n$ labels add to each slot in $J$ the matrix
$$
 C_{J,i}=
 \frac{\sum_{j\in J} d_j-2\sum_j d_j/(n-1)}{\binom{n-2}{2}} I+
 \frac{\sum_{j\in J}(X_i-X_j)}{n(n-2)}.
$$

The first term is common to the three slots and the second sums to zero within the triple. To check a label marginal use $\binom{n-1}{2}$ occurrences of $i$ and $n-2$ occurrences of each pair. The scalar corrections sum to $d_iI$ and the remaining corrections sum to $X_i$. Also
$$
 \|C_{J,i}\|\le\epsilon\left[
 \frac{3+2n/(n-1)}{\binom{n-2}{2}}+\frac8{n(n-2)}\right].
$$
The checker verifies this is strictly less than the floor in Section 3. The corrected effects remain positive. They sum exactly to the noisy POVM and their triple weights sum to one. Section 2 completes the simulation.

## 5. Robustness

For any POVM $F_i$ with the same labels and
$$
 \|F_i-E_i\|_{\rm op}\le .00447\,\operatorname{tr}E_i=:e_i,
$$
use the simulation just proved with probability $v/u$ for $v=.79313$. The remaining target equals
$$
 D_v(F_i-E_i)+(1-v/u)(\operatorname{tr}E_i)I/3 .
$$
Produce $D_v(F_i-E_i)+e_i I$ using a binary measurement with probability $2e_i$ for each label of positive $e_i$. This is feasible because the first term has norm at most $e_i$ and $2\sum e_i=.02682<1-v/u$. After these branches, the deficits are nonnegative scalar matrices. All unused branches and binary complements sum to the same scalar total and can be relabelled in the required proportions.

## Floating-point discovery

An initial maximization had numerical errors on two instances and reported several approximate solver statuses. None of those optimal values is certified. Solving instead at a fixed interior value produced strictly positive matrices on all ten inputs, which were rounded and checked as above. With NumPy, SciPy and Clarabel, use a disposable copy for regeneration.

~~~sh
python3 solve.py maximize
python3 solve.py
python3 -IS verify.py
~~~

[Initial maximization](maximize.log) · [fixed feasibility solves](solve.log).
