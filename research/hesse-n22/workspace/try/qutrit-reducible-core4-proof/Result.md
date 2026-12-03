# Exact Global Proof of `Core-3` / `Core-4` on the `Flag ⊕ Qubit` Stratum & Bessel-Schoenberg Diagnostics

**Unrestricted `v_3 ≥ 3/4` on general irreducible qutrit frames remains OPEN.**
Status labels: **exact** (algebraic/rational ring identities and outward-rounded intervals verified via standalone zero-dependency `python3 -IS` from `/tmp`), **float** (HiGHS LP / Clarabel SOCP / Powell numerical diagnostics). No archived folder in `try/` was modified.

## 1. Exact Theorems (`verify_reducible_core4.py`, SHA-256 `819f538b…`)

~~~sh
cd /tmp && python3 -IS "/Users/vii/Projects/harness/proof-harness/hesse conjecture/try/qutrit-reducible-core4-proof/verify_reducible_core4.py"
~~~

Passes 40 exact checks and rejects 5/5 injected mutations.

### Theorem 1 (exact — resolves `MASTER_RESEARCH_LOG.md` Frontier B, Sub-target (i))
For every Parseval frame in $\mathbb{C}^3$ consisting of an orthogonal flag ray $P_f = |e_3\rangle\langle e_3|$ ($c_f = 1$, or split arbitrarily by ray-splitting invariance) and **any** finite complex qubit Parseval frame $\sum_{a=1}^m c_a P_a = \Pi_E$ ($m \ge 2$, arbitrary weights $\sum_{a=1}^m c_a = 2$), and for **all** PSD operators $Y_i \succeq 0$ ($Y_i P_i = 0$, including arbitrary cross-block off-diagonal entries):
$$\sum_{|T|=3} c_i c_j c_k D_T \min\!\big(L_i(T; Y),\; L_j(T; Y),\; L_k(T; Y)\big) \;\le\; \frac{1}{12} \sum_i c_i \operatorname{tr}(Y_i)$$
(and strictly $< \frac{1}{12} \sum_i c_i \operatorname{tr}(Y_i)$ whenever $\sum_i c_i \operatorname{tr}(Y_i) > 0$ on any finite frame). Since `Core-4` $\le$ `Core-3` pointwise, `Core-4` holds globally on the entire `flag ⊕ qubit` stratum for all $m \ge 2$.

**Proof ingredients (15 lines, pure classical analysis + SOS):**
1. **Exact $2\times 2$ Helstrom geometric-mean majorization:** On each active triple $T = \{a, b, f\}$, let $p_a = \langle \psi_a^\perp | Y_a | \psi_a^\perp \rangle$, $q_a = \langle e_3 | Y_a | e_3 \rangle$, and $y_{f,a} = \langle \psi_a^\perp | Y_f | \psi_a^\perp \rangle$. Then $L_f(a,b) = \frac{1}{2}\big(p_a + p_b - \sqrt{(p_a - p_b)^2 + 4 p_a p_b(1 - x_{ab})}\big)$ satisfies
   $$L_f(a, b) \;\le\; \sqrt{p_a p_b}\,\big(1 - \sqrt{1 - x_{ab}}\big)$$
   via the exact polynomial SOS identity $\big[(u^2 - v^2)^2 + 4 u^2 v^2 s^2\big] - \big[(u - v)^2 + 2 u v s\big]^2 = 4 u v (1 - s)(u - v)^2 \ge 0$ ($p_a = u^2, p_b = v^2, \sqrt{1-x_{ab}} = s \in [0, 1]$).
2. **Contracted linear anchor bounds:** Choosing $(u_a = \psi_a, u_b = e_3, u_f = \psi_a^\perp)$ gives $L_a(a, b) \le q_b + y_{f,a}$. With $\theta = \frac{1}{12}$, summing $\theta(L_a + L_b)$ against $w_{ab} = c_a c_b (1 - x_{ab})$ uses $\sum_{b \ne a} c_b(1 - x_{ab}) = 1$ and $\sum_a c_a(\Pi_E - P_a) = \Pi_E$ to yield $\frac{1}{12}\big(c_f \operatorname{tr}(Y_f) + \sum_{a=1}^m c_a q_a\big)$ identically.
3. **Rodrigues–Bochner–Schoenberg Legendre negativity:** Writing Bloch inner products $w = \vec{r}_a \cdot \vec{r}_b = 1 - 2u$ ($u = 1 - x_{ab}$), the symmetric kernel $K(w) = u(1 - \sqrt{u}) = \sum_{\ell=0}^\infty \hat{K}_\ell P_\ell(w)$ has exact rational Legendre coefficients (via Rodrigues' formula $P_\ell(1-2u) = \frac{1}{\ell!}\frac{d^\ell}{du^\ell}[u^\ell(1-u)^\ell]$ and $\ell$-fold integration by parts):
   $$\hat{K}_0 = \frac{1}{10}, \qquad \hat{K}_1 = \frac{1}{70}, \qquad \hat{K}_\ell = -\frac{18}{(2\ell - 3)(2\ell - 1)(2\ell + 3)(2\ell + 5)} < 0 \quad (\forall \ell \ge 2),$$
   with exact telescoping antiderivative $F(\ell) - F(\ell+1) = |\hat{K}_\ell|$, $F(\ell) = \frac{3}{16}\big(\frac{1}{2\ell-3} - \frac{1}{2\ell-1} - \frac{1}{2\ell+1} + \frac{1}{2\ell+3}\big)$, confirming uniform convergence $\sum_{\ell=2}^\infty |\hat{K}_\ell| = F(2) = \frac{4}{35} = \hat{K}_0 + \hat{K}_1$ ($K(1) = 0$).
4. **Orthogonal $\sqrt{c}$-projection split:** Dropping the negative-definite $\ell \ge 2$ spherical-harmonic terms and decomposing $\xi_a = \sqrt{c_a p_a} = \alpha\sqrt{c_a} + \eta_a$ with $\langle \sqrt{c}, \eta \rangle = 0$ ($\|\xi\|_2^2 = 2\alpha^2 + \|\eta\|_2^2$, $\sum c_a \vec{r}_a = \vec{0}$) gives
   $$\frac{5}{12} \sum_{a,b=1}^m \xi_a \sqrt{c_a c_b}\, K(\vec{r}_a \cdot \vec{r}_b)\, \xi_b \;\le\; \frac{5}{12}\left[\frac{1}{10}(2\alpha)^2 + \frac{1}{70}(2\|\eta\|_2^2)\right] = \frac{1}{12}(2\alpha^2) + \frac{1}{84}\|\eta\|_2^2 \;\le\; \frac{1}{12}\sum_{a=1}^m c_a p_a.$$

### Theorem 2 (exact — Sharp Kernel-Contact Noncommutative Bessel Inequality)
For every Parseval frame $\sum_{a=1}^n c_a P_a = I_d$ on $\mathbb{C}^d$ and all $Y_a \succeq 0$ with $Y_a P_a = 0$:
$$\sum_{a, b = 1}^n c_a c_b \operatorname{tr}\!\big(Y_a^{1/2} Y_b^{1/2}\big) \;\le\; (d - 1) \sum_{a=1}^n c_a \operatorname{tr}(Y_a)$$
(constant $2$ in $d = 3$, sharp with exact equality $= 6$ on Hesse at $Y_a = \frac{1}{2}P_a^\perp$).

### Theorem 3 (exact — Off-Diagonal Parseval Conservation for Two-Point Reduction)
For every Parseval frame $\sum_{a=1}^n c_a P_a = I_3$ and pivot ray $j$, the phase-fixed conditional ball measure $\nu_j$ on $P_j^\perp \cong \mathbb{C}^2$ ($\langle \psi_j | \psi_a \rangle = \sqrt{1 - t_a} \ge 0$) satisfies $\int \sqrt{1 - t}\, \phi\, d\nu_j(\phi) = 0 \in \mathbb{C}^2$, inducing the exact two-point zero-sum family $\Psi_f(t, t', p, \theta) = \big(f(t)\sqrt{1-t'} + f(t')\sqrt{1-t}\big)\sqrt{t t' p}\cos\theta$.

---

## 2. Diagnostic Findings on Existing Frontiers (float)

1. **Frontier A (`qutrit-two-point-lock` Gate 2a):**
   - Adding the omitted off-diagonal Parseval zero-sum family $\Psi_f$ raises `Gate 2a` only from `v_iso = 0.7200` to **`v_iso = 0.7226`** (`kappa = 0.09246`, 4 cutting-plane rounds).
   - **Structural obstruction:** A triple-local law $q(G_T)$ depending only on the unweighted triple $G_T$ cannot simultaneously protect rare rays ($c_0 \to 0$, e.g. `[(1,1,1)/√3, e_1, e_2]`) across frames where different vertices of $G_T$ carry $c_r \to 0$, nor can a single $M_2(\nu_r)$ value be shared across all three roles of $T$ (since e.g. Flagged Tetrahedron has $M_2 = 1/6$ on qubit rays and $M_2 = 0$ on the flag).
2. **No-`min` Christoffel + Flag-Transfer Rules on `Core-4` (`qutrit-core4-proof` Track 1):**
   - The 77–107 failures on the 195-frame pool (`≤ 0.660`) came from rare rays ($c_0 \approx 5\times 10^{-4}$) and from keeping weight on $P$ instead of $L_{\text{flag}}$ when $\sigma_a = x_{ab} + x_{ac} \to 0$.
   - Combining Christoffel ray-density $\gamma_a^{(m)} = \sum_b c_b x_{ab}^m$ ($m = 8, 12$) with flag transfer $(1 - \sigma_a/\theta)_+^2$ cleared **`195 / 195` frames (`0 fails`, worst `v_crit = 0.75547`)** on the saved pool, **but** a live Powell frame adversary pushed it back down to **`v_crit = 0.7288`** (`n = 7`) / **`0.72998`** (`n = 5`) by exploiting $Y$-oblivious arithmetic-mean seams. Thus preserving $Y$-concavity / geometric-mean coupling ($\sqrt{\mu_a \mu_b}$) is essential.
