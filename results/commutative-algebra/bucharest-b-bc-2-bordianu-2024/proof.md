# B-BC-2: Bordianu–Cimpoeaş (arXiv:2411.10844) Conjecture 3.16 for the cycle C_n

J_n ⊂ S = K[x_1,…,x_n] is the edge ideal of the cycle C_n (n ≥ 3). I_n is the edge ideal of the path.

| part | statement | status |
|---|---|---|
| (3) | hdepth(J_n) ≥ ⌊2n/3⌋ for all n ≥ 3 | **proved** (below) |
| (2) | hdepth(I_n) − hdepth(J_n) ∈ {0,1} | open here; exact reduction in §5; numerics to n = 3019 in B-BC-1/numerics.md |
| (1) | hdepth(S/I_n) − hdepth(S/J_n) ∈ {0,1} | open here; exact reduction in §5 |

The proof of (3) uses the same method and the same certified inequalities as
B-BC-1/proof_gf.md (path case). Not peer reviewed.

## 0. Set-up

For j < n, α_j(J_n) = C(n,j) − i_j(C_n), where i_j(C_n) = (n/(n−j))C(n−j,j). Fix q with
⌈n/2⌉ ≤ q ≤ n−1, and put m = n − q and b = q + 1 − k for 0 ≤ k ≤ q. As in the path case,

  β^q_k(J_n) = C(m+k−1,k) − γ^J_k,   γ^J_k = [u^k] L_n(u)(1+u)^{−b},

where L_n(u) = Σ_j i_j(C_n)u^j is the independence polynomial of C_n. Only j ≤ k ≤ q < n
occur. For q = ⌊2n/3⌋: n = 3r gives (m,q) = (r,2r); n = 3r+1 gives (r+1,2r); n = 3r+2 gives
(r+1,2r+1). So m = ⌈n/3⌉ ≥ 1 and q ≤ 2m, that is,

  b + k = q + 1 ≤ 2m + 1.                                                         (0.1)

## 1. Closed form

**Lemma 1.** Put R(w) = (1−w²)/(1−w³) and γ(M,b,k) := [w^k](1+w)^M R(w)^b. Here (1+w)^M is
the binomial series when M < 0, and γ(M,b,k) := 0 for k < 0. Then for 0 ≤ k ≤ q,

  γ^J_k = [w^k] (1+2w)(1+w)^{m−2} R^b = γ(m,b,k) − γ(m−2,b,k−2).

*Proof.* Substitute u = w + w², so 1 + u = 1+w+w². The roots of z² = z + u are 1+w and −w.
Splitting on whether vertex n is used gives L_n = I_{n−1} + u I_{n−3} (n ≥ 3, with I_0 = 1),
where I_N is the path polynomial. With the Binet form I_N = (z_1^{N+2} − z_2^{N+2})/(z_1 − z_2)
and u = −z_1z_2, this equals z_1^n + z_2^n. So L_n(w+w²) = (1+w)^n + (−w)^n. The residue change of variables
[u^k]H = [w^k]H(w+w²)(1+2w)(1+w)^{−k−1} (B-BC-1, Lemma 1) gives
γ^J_k = [w^k]((1+w)^n + (−w)^n)(1+2w)(1+w)^{−k−1}(1+w+w²)^{−b}. The (−w)^n term has no
w^k coefficient since k < n. Also n − k − 1 = m + b − 2 and (1+w)^b(1+w+w²)^{−b} = R^b. For the
second form, (1+w)^m − (1+2w)(1+w)^{m−2} = w²(1+w)^{m−2}. ∎

Comparison with the path (B-BC-1): γ^I_k = γ(m,b,k). So, at the same n, q, k,

  β^q_k(J_n) = β^q_k(I_n) + γ(m−2, b, k−2),  and  γ(m−2,b,k−2) = β^{q−2}_{k−2}(S'/I_{n−4})     (1.1)

where S' has n−4 variables. The second identity is B-BC-1 Lemma 1 for n−4, q−2, k−2. It also
follows from the count i_j(P_n) − i_j(C_n) = i_{j−2}(P_{n−4}).

`cyc_exact.py` checks Lemma 1 exactly against the definition for 3 ≤ n ≤ 45, every q in
[⌈n/2⌉, n−1] and every k.

So (3) follows from the next statement.

**Theorem.** For integers m ≥ 1, b ≥ 1, k ≥ 0 with b + k ≤ 2m+1:
  γ(m,b,k) − γ(m−2,b,k−2) ≤ C(m+k−1,k).

The cases k = 0, 1 hold with equality.

## 2. Case b ≤ m (all m)

Since R^b = Σ_s (−1)^s C(b+s−1,s) w^{2s}(1+w)^{−s},

  γ^J_k = Σ_s (−1)^s T^J_s,  T^J_s = C(b+s−1,s)·[C(m−s, k−2s) − C(m−2−s, k−2−2s)],
  C(m+k−1,k) = Σ_s U_s,  U_s = C(m+s−1,s) C(m,k−2s).

(Terms with s > m have degree ≥ 2m+2 > k.) So C(m+k−1,k) − γ^J_k = Σ_s (U_s − (−1)^s T^J_s).
Each summand is ≥ 0:

* **s ≤ m−2.** All binomials are ordinary, so 0 ≤ T^J_s ≤ C(b+s−1,s)C(m−s,k−2s) ≤ U_s, since b ≤ m.
* **s = m.** This needs k ≥ 2m, so (b,k) = (1,2m). Then T^J_m = 1 ≤ U_m = C(2m−1,m).
* **s = m−1.** This needs k ≥ 2m−2 and b ≤ 2m+1−k.
  * k = 2m−2: T^J = C(b+m−2, m−1)·1.
  * k = 2m−1: T^J = C(b+m−2, m−1)·1.
  * In both, 0 ≤ T^J ≤ C(b+m−2, m−1)·C(m, k−2m+2) ≤ U_{m−1}.
  * k = 2m (then b = 1): T^J = C(1,2) − C(−1,0) = −1. The summand is U_{m−1} + (−1)^{m−1}, with
    U_{m−1} = C(2m−2,m−1)C(m,2) ≥ 1 for m ≥ 2. For m = 1 (s = 0) the summand is 0 + 1.

Hence the Theorem holds for b ≤ m. ∎

## 3. Case b ≥ m+1, k ≥ 2, m ≥ M0 = 160

Here k ≤ 2m+1−b ≤ m, and β = b/m ∈ (1, 2).

### 3a. k ≤ √m

Write D_s = C(m−s,k−2s) − C(m−2−s,k−2−2s). By Pascal twice, D_s = C(M+1,K) + C(M,K−1) with
M = m−2−s ≥ 0 and K = k−2s. So D_s > 0 while k−s ≤ m−1, which holds here. Also

  D_{s+1}/D_s ≤ max( C(M,K−2)/C(M+1,K), C(M−1,K−3)/C(M,K−1) ) ≤ K(K−1)/(M(M−K+2))

(mediant inequality). Hence, for 1 ≤ s with T^J_{s+1} ≠ 0, using (b+s)/(s+1) ≤ (b+1)/2,
K(K−1) ≤ (k−2)(k−3), M ≥ m−2−k/2, M−K+2 = m−k+s ≥ m−k+1 and b+1 ≤ 2m+2−k:

  T^J_{s+1}/T^J_s ≤ (2m+2−k)(k−2)(k−3) / ((2m−4−k)(m−k+1)) =: F(k)/G(k).

* F increases on [3,√m]: F′ ≥ (2m+2−√m) − m > 0.
* G decreases for x < 3m/2 − 3/2.
* At x = √m, G − F = 8x³ − 20x² + 19x − 16. This is 6 at x = 2, and its derivative
  24x² − 40x + 19 is > 0 (negative discriminant).

So F(k) ≤ F(√m) ≤ G(√m) ≤ G(k) for 3 ≤ k ≤ √m, and F(2) = 0. So (T^J_s)_{s≥1} is
nonnegative and nonincreasing. Then γ^J ≤ T^J_0 = C(m,k) − C(m−2,k−2) ≤ C(m+k−1,k). ∎

### 3b. k > √m

F_J(w) = (1+2w)(1+w)^{m−2}R^b = (1+w)^m R^b · g(w), with g = (1+2w)/(1+w)². On |w| = r, put
x = 2r cos θ. Then |g|² = (1+4r²+2x)/(1+r²+x)². Its maximum over real x is at x = −3r², where it
equals 1/(1−2r²). So |g| ≤ (1−2r²)^{−1/2}.

The Cauchy bounds of B-BC-1 §3b then apply word for word, with the extra factor. They use
r = k/(m+k) ≤ 1/2 and the certified inequalities (A′) (r ≤ 1/10) and (B′) (nine intervals up to
51/100), checked exactly by B-BC-1/gf_certify.py. This gives:

* (A′): |γ^J_k|/C(m+k−1,k) ≤ e^{−(3/2)mr²}·(π/√2)·(10/9)·e^{1/(12m)+1/(12k)}·(1−2/100)^{−1/2}.
  At m = 160 and k > √m this is ≤ 2.511/3.627 < 1, and it decreases in m.
* (B′), interval i: |γ^J_k|/C(m+k−1,k) ≤
  e^{−mσ_i}·√(2πm r_{i+1}/(1−r_{i+1})²)·e^{1/(12m)+1/12}·(1−2r_{i+1}²)^{−1/2} < 1 for m ≥ 160.
  The smallest log-margin is 0.097, on [1/10, 3/25] (`cyc_constants.py`).

So the Theorem holds for m ≥ 160. ∎

## 4. Finite part

⌈n/3⌉ ≤ 159 holds exactly when n ≤ 477. `cyc_exact.py` computes β^{⌊2n/3⌋}_k(J_n) exactly for
3 ≤ n ≤ 477 and all k. All values are ≥ 0. With §§2–3, this proves (3) for all n ≥ 3.

`cyc_sanity.py` is an extra check, not used in the proof. It verifies the Theorem exactly for
m ≤ 120 and all b + k ≤ 2m+1, and the §3a monotonicity for 4 ≤ m < 300.

## 5. Parts (1) and (2): exact reduction, no proof

By (1.1), at equal n, q, k:

  β^q_k(J_n) − β^q_k(I_n) = −(β^q_k(S/J_n) − β^q_k(S/I_n)) = β^{q−2}_{k−2}(S'/I_{n−4}).

So (2) is equivalent to two statements:
* (2a) β^{h+1}(J_n) has a negative entry, where h = hdepth(I_n).
* (2b) β^{h−1}(J_n) ≥ 0. Since β^{q−1} is the sequence of partial sums of β^q, this reads
  Σ_{i≤k} β^{h}_i(I_n) + Σ_{i≤k} β^{h−2}_{i−2}(S'/I_{n−4}) ≥ 0 for all k.

(1) has the same form for the quotients. Both are statements about where an oscillating
coefficient sequence first changes sign: the complex saddle in B-BC-1/numerics.md. The
correction term β^{h−2}(S'/I_{n−4}) is of the same exponential order as the margin, so
the crude bounds of §3 cannot separate them. A proof would need two-sided asymptotics with
explicit error terms at the oscillating saddle. This was not attempted to completion. Status:
open (numerically true for n ≤ 3019).

## Replay

```
PY=python3
cd state/jobs/bucharest-unsolved/solve
(cd B-BC-1 && $PY gf_certify.py)        # (A'), (B') exact Bernstein certificates
(cd B-BC-2 && $PY cyc_constants.py)     # m-conditions at M0 = 160 with the |g| factor
(cd B-BC-2 && $PY cyc_exact.py 477)     # Lemma 1 identity (n <= 45) + finite range n <= 477
(cd B-BC-2 && $PY cyc_sanity.py 120)    # optional cross-checks
```
