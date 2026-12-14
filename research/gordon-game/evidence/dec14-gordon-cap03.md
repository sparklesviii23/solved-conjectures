# Gordon: retrospective caps and low-weight visits

Companion to dec14-gordon-dyn03.md §§1–3. Joint with lane 01, whose tail-penalty modification supplies the uniform clock. Auxiliary strategy invariant only.

## 1. Statement and order of choice

Fix a block of length at most βp B responses with fresh eligible mass at least cp before the filter below. We use normalized counting measure μ on G and real L² pairing. All destinations belong to a fixed initial board Y₀ with indicator m. Let
\[
 M\ge100/c,\quad \Lambda=M\beta,\quad K>1,\quad 0<\alpha<1/2.
\]
All these constants are fixed **before** the sign-controller thresholds. Write n_i for the indicator of earlier B destinations in this block, with n_* its final value. After the thresholds are specified, any bounded phase complexity N and any ζ>0 may be requested.

There is a multiplier φ_i, zero outside Y₀ and in [0,1], which can be applied to the existing rule weights at each turn. This leaves fresh eligible mass ≥cp/2, and the weighted pressure lemma of dyn03 §§1–3 applies with the common modulus from §3 below. On every partition Q of complexity ≤N there exist nonnegative numbers e_C of sum ≤ζβ for cells C∈Q, and a nonnegative final function H of mean ≤2β/K, such that simultaneously at all times and on every cell
\[
 \int_C n_i\ge (1-\alpha)\Lambda\int_C(m-\phi_i)-e_C,\qquad
 \int_C n_*\le\Lambda\int_Cm+\int_C H+e_C. \tag{1}
\]
Here and below ∫ denotes integration in μ. Neither the controller nor the multiplier anticipates Q.

As a result, if g is [−1,1]-valued and Q-measurable,
\[
 \left|\int_G g n_*\right|\le \Lambda\int_G |g|m+(2/K+\zeta)\beta. \tag{2}
\]
Also, for any decreasing boards Y_i⊆Y₀ with μ(Y₀∖Y_end)≤2β+o(1), the fraction in units of p of visits y_i whose cell C has
\[
 \int_C \phi_i 1_{Y_i}\le\theta\int_Cm \tag{3}
\]
is at most
\[
 \beta\,\frac{\alpha+\theta+2\Lambda+2/K+2\zeta}{1-\alpha-\theta}+o(1)
 \quad (0<\theta<1-\alpha). \tag{4}
\]
Different Q-cells may first satisfy (3) at different times. These conclusions hold pathwise, including at truncated horizons.

## 2. Positive dual with capped slope

Choose b>0 and 0<σ<1, each arbitrarily small after N and ζ. Let
\[
 \psi_0(t)=\int_0^t [u]_0^1\,du,\qquad [t]_0^1=\min(1,\max(0,t)).
\]
For real functions w define
\[
 \Psi(w)=\int_G\Big(\Lambda m\psi_0(w)+\tfrac{\sigma}{2}w^2+\tfrac12(w-K)_+^2\Big)
              +b\|\widehat w\|_1,\qquad
 \Phi(n)=\sup_w(\langle n,w\rangle-\Psi(w)).
\]
At the unique maximizer w put
\[
 W=[w]_0^1,\quad h=(w-K)_+,\quad
 G=\Lambda m W+\sigma w+h.
\]
Then, by the same subgradient argument as dyn03 §5,
\[
 \|\widehat{n-G}\|_\infty\le b,\qquad
 |\widehat{n-G}(\xi)|=b\quad\text{on }\operatorname{supp}\widehat w . \tag{5}
\]
Scaling along w gives
\[
 \Phi(n)=\int_G\Big(\tfrac{\Lambda}{2}m W^2+\tfrac{\sigma}{2}w^2+Kh+\tfrac12h^2\Big). \tag{6}
\]
In particular the global tail penalty is important even where m vanishes. A crude bound valid without any induction is Φ≤K+1: if n=0 pointwise the supremand there is nonpositive, while for n=1 it is ≤sup_s(s−(s−K)_+²/2)=K+1/2. Thus ‖G‖₂ is bounded independently of σ,b, using (6). By (5), the number of nonzero modes of w is O_{M,K,β}(b⁻²).

Use the multiplier φ_i=mχ(W_i), where χ is one through 1−α and decreases linearly to zero at 1, and i denotes the variables of the maximizer for n_i. A selected y_i has w_i(y_i)<1. As in dyn03 §5, σ-strong convexity and the union of the Fourier supports before and after a move show
\[
 \Phi(n_i+1_{\{y_i\}})-\Phi(n_i)
 \le w_i(y_i)/p+O_{M,K,\beta}\big((\sigma b^2p^2)^{-1}\big)
 \le 1/p+o(1/p).
\]
Therefore total positive variation is at most β+o(1) and Φ≤2β throughout, with the harmless factor 2 for sufficiently large p. By (6),
\[
 \int m W_i^2\le 4/M,\quad
 \|\sigma w_i\|_2\le2\sqrt{\sigma\beta},\quad
 \int h_i\le 2\beta/K,\quad\|h_i\|_2\le2\sqrt\beta . \tag{7}
\]
The region inside Y₀ where the multiplier differs from one has measure ≤4/(M(1−α)²)<c/2. This proves the fresh-mass claim and closes the induction. A subsequent separate level-zero restriction is permitted whenever its required mass survives.

## 3. Variation independent of b and σ

The smooth part of Ψ has coordinatewise nondecreasing derivative Lipschitz with constant at most Λ+2. The scalar Bregman inequality used in dyn03 §5, or direct integration of this derivative, gives for s<t
\[
 \frac{\|G_t-G_s\|_2^2}{2(\Lambda+2)}
 \le\Phi(n_s)-\Phi(n_t)+\langle n_t-n_s,w_t\rangle
 \le |\Phi(n_s)-\Phi(n_t)|+K(t-s)/p+2\sqrt{\beta(t-s)/p}.
\]
The second inequality uses n_t−n_s≥0, w_t≤K+h_t, (7) and disjointness of added labels. On Y₀, monotonicity of all three terms in the scalar derivative gives |W_t−W_s|≤|G_t−G_s|/Λ. Thus in the clock
\[
 u_i=i/p+\operatorname{TV}(\Phi(n_0),\ldots,\Phi(n_i)),
\]
of bounded length ≤5β+o(1), the multiplier has L¹ modulus
\[
 \omega_{\rm cap}(v)=\frac{\sqrt{2(\Lambda+2)((K+1)v+2\sqrt{\beta v})}}{\alpha\Lambda}.
\]
This depends only on the constants fixed before the controller. Use the sum with the previous rule's modulus, and the combined clock if needed. The proof in dyn03 §§1–3 only needs a bounded number of intervals per required tolerance. Group times within the prescribed clock distance of each first index, as in dyn03 §5. All bounds hold simultaneously over intervals, so this is valid even when the clock is chosen retrospectively.

## 4. Retrospective guarantees

For every requested complexity-N cell C, uniformly in i,
\[
 \Big|\int_C(n_i-\Lambda m W_i-h_i)\Big|\le e_C,\qquad \sum_C e_C\le\zeta\beta .
\]
Indeed (5) gives arbitrarily small error against any cell via bounded-complexity Fejér approximation in L² and uniformly bounded L² norms of n_i,G_i, as b→0. The remaining σw_i error is uniformly ≤2√(σβ) by (7). Bound each error by ζβ divided by the predetermined maximum number of cells. Since W_i≥(1−α)(1−χ(W_i)) and at most one, and h_i≥0, this proves (1) with H=h_final. Summing gives (2). The same estimate for a truncated block uses its own final h.

For (4), on each cell C ever satisfying (3) choose its first such time i_C. Write J for their union. By (1),
\[
 \int_C n_{i_C}
 \ \ge\ (1-\alpha-\theta)\Lambda\int_Cm
       -\Lambda\mu(C\cap(Y_0\setminus Y_{\rm end}))-e_C.
\]
The total counted visits in C, including the first one if it is counted, are at most p∫_C(n_*−n_{i_C}), since n_{i_C} excludes the current draw. Let d=α+θ and E=(2Λ+ζ)β+o(1). Summing the lower bound gives (1−d)Λ∫_J m≤β+E. Hence
\[
 {1\over p}\#\{\text{visits satisfying (3)}\}
 \le d\Lambda\int_J m + E+(2/K+\zeta)\beta
 \le\frac{d(\beta+E)}{1-d}+E+(2/K+\zeta)\beta.
\]
This is at most (4). For the unchanging board take 2Λ=0 in the numerator of (4), meaning simply omit that debit. This concludes the weighted-cap lemma.
