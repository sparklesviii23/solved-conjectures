# The Q-free rank-1 dual theorem: claim (1) is false

**Verdict.**
- **Claim (1) of the Target Theorem is false (exact).** Pinch 1 alone, $\lambda_{\max}(\sum_iw_i\lvert v_i\rangle\langle v_i\rvert)\le4/5$, does **not** force a basis with
$\sum_a\max_is_i(1/15-\lvert\langle u_a,v_i\rangle\rvert^2)\ge0$. An explicit coplanar triple of rays defeats it.
- The failure is structural, not numerical. A short proof below shows the rank-1 lock at $v=4/5$ fails for **every** coplanar triple at Bloch height $3/5$ whose horizontal barycentric weights are unequal.
- **Claim (2), the sharp $G^*$ margin at $v=3/4$, is neither proved nor disproved.** Every float search here stays at or above $G^*$.
- **Proved exactly:** the pair lemmas. Any two rays with $\lvert\langle v_i,v_j\rvert^2\le9/25$ win at $v=4/5$, and any two with overlap $\le7/16$ win at $v=3/4$, for every cost weight and any other rays.
- No full proof of a rank-1 statement at $3/4$ was obtained.

Labels:
- **exact:** `verify_rank1_dual.py`, standard library only, run as `python3 -IS` from `/tmp`; it rejects 8 of 8 injected mutations.
- **float:** Clarabel SDPs and a CUDA adversary (PyTorch 2.11, complex64) on a Quadrillion NVIDIA L4.
- **proof:** pen-and-paper arguments, stated as such.

No existing folder in `try/` was modified.

## Reformulation (proof)

Write $\tau=(1-v)/3$ and $F_\tau(s)=\max_U\sum_a\max_is_i(\tau-\lvert\langle u_a,v_i\rangle\rvert^2)$.

1. **Labels decouple by column.** So $F_\tau(s)=\max$ over labelled bases of $\sum_as_{\ell_a}(\tau-o_{a\ell_a})$, which is linear in $s$.
2. **Minimax over $s$.** $\min_sF_\tau(s)\ge0$ for all $s$ if and only if there is a mixture $N$ of labelled bases with $\langle v_i\rvert N_i\lvert v_i\rangle\le\tau\,\mathrm{tr}N_i$ for every $i$. This is a Q-free rank-1 lock.

   Its optimal margin $\varepsilon(\tau)$ equals $\min_{\sum s=1}F_\tau(s)$. `rank1.py` solves it as an SDP over the archived mixture parametrisation.
3. **Pinch 1 in dual form.** $\min_w\lambda_{\max}(V(w))=\max_\rho\min_i\langle v_i\rvert\rho\lvert v_i\rangle$, by Sion's theorem.
4. **Coplanar picture.** If all $v_i$ lie in a plane $E$ with Bloch vectors $n_i$, every basis maps to a closed triangle $y_1+y_2+y_3=0$ with $\lvert y_a\rvert\le1$ and $\sum\lvert y_a\rvert=2$. The column loss is $(\lvert y_a\rvert+y_a\cdot n_i)/2$. Pinch 1 becomes $\operatorname{dist}(0,\operatorname{conv}\{n_i\})\le3/5$.

## Why claim (1) fails (proof)

Take coplanar $n_1,n_2,n_3$ at height $h=3/5$, so $n_a=\tfrac35\nu+\tfrac45e_a$ with horizontal unit vectors $e_a$. Assume $0\in\operatorname{int}\operatorname{conv}\{e_a\}$, with barycentric weights $\lambda_a$. Then $V(\lambda)$ has spectrum $(4/5,1/5,0)$, so Pinch 1 holds with equality.

1. **Total net of any basis.** For any labelled basis, put $c=\tfrac35\nu$. Then $\lvert c-n_i\rvert=4/5$ for every $i$, and
   $$\sum_a(\tau-\mathrm{loss}_a)=3\tau-1-\tfrac12\sum_ay_a\cdot n_{\ell_a}=3\tau-1+\tfrac12\sum_ay_a\cdot(c-n_{\ell_a})\le3\tau-1+\tfrac45 .$$
   At $\tau=1/15$ the right side is $0$.
2. **When equality holds.** Equality requires each $y_a$ to be antiparallel to $e_{\ell_a}$, with closure. With three non-antipodal directions this forces distinct labels and $\lvert y_a\rvert=2\lambda_a$. So the equality basis is the anti-aligned triangle $T$. Its label $a$ nets exactly $\tfrac1{15}-\tfrac{\lambda_a}5$.
3. **No mixture survives.** A mixture with every label's net $\ge0$ has total $\le0$. So it uses only $T$, and then every $\lambda_a=1/3$. If the $\lambda_a$ are unequal, no such mixture exists.

So $\varepsilon(1/15)<0$, and by compactness some $s$ gives $F_{1/15}(s)<0$. The $v=4/5$ threshold is attained only by the equilateral (lights) configuration. Every unequal-weight triangle at the same height lies strictly below it.

## Exact results (`verify_rank1_dual.py`, `rank1_certificates.json`)

| Claim | Statement |
|---|---|
| (P) | $225(x+y)^2-324xy-(11x+13y)^2=8(13x-7y)(x-y)$, checked as a polynomial identity. Pattern $(i,i,j)$ with $s_i\ge s_j$ has value $m=(x+y-R)/2$, where $R^2=(x+y)^2-4xyc$. Hence $m\le(2x+y)/15$ whenever $c=\lvert\langle v_i,v_j\rangle\rvert^2\le9/25$. **Any pair with overlap $\le9/25$ wins at $v=4/5$**, for every $s$ and whatever other rays are present. |
| (P′) | $36(x+y)^2-63xy-(4x+5y)^2=(20x-11y)(x-y)$. **Any pair with overlap $\le7/16$ wins at $v=3/4$.** |
| (C) | Three rays $v_k=(0,2,z_k)$ with $z_k\in\mathbb Q(\omega)$ and $\lvert z_k\rvert=1$ exactly, at azimuths about $0^\circ,93.7^\circ,194.8^\circ$. All Bloch heights are exactly $3/5$ and all pair overlaps exceed $9/25$. Exact barycentric $w$ gives $\tfrac45I-V(w)\succeq0$, so Pinch 1 holds. For an exact $s\approx(0.381,0.237,0.381)$, each of the 10 label multisets has a dual certificate $s_\ell P_\ell-H-\eta_aI\succ0$ (LDL) with $\mathrm{tr}H+\sum\eta>\tfrac1{15}\sum s_\ell$. Therefore **every labelled basis has payoff $\le-2.535\times10^{-3}\sum s$ at $v=4/5$.** |

The 8 mutations are:
- τ set to 1/12, where the lock holds;
- one multiset dropped;
- η raised;
- the Pinch witness replaced by a vertex;
- a ray moved off the 3/5 cone;
- a pair-lemma constant changed;
- one weight set to 0;
- H bumped.

All are rejected. [Log](out/verification.log) · SHA-256: `verify_rank1_dual.py` `58584b7e…95b7`, `rank1_certificates.json` `23ed8746…5968`

## Float: CUDA adversary plus CPU SDP re-solve

`gpu_adversary.py` runs on an NVIDIA L4 with batch 2048 and 1200 outer steps. It minimises $F_\tau(v,s)$ plus a Pinch-1 penalty, with an Adam ascent over $U=\exp(iH)$ inside each step, 32 unitaries per configuration. The inner maximum is approximate, so every finalist is re-solved by the CPU SDP (`finalists.py`).

Each row is one CUDA run (12 finalists re-solved). $\varepsilon(\tau)=\min_{\sum s=1}F_\tau(s)$. A row's minima can come from different finalists. All 72 finalists satisfy Pinch 1.

| GPU run | $n$ | min $\varepsilon(1/15)$ | min $\varepsilon(1/12)$ | min rank-1 visibility |
|---|---:|---:|---:|---:|
| $\tau=1/15$ | 3 | $-0.000777$ | $+0.015946$ | 0.797669 |
| $\tau=1/15$ | 4 | $-0.000302$ | $+0.011935$ | 0.798755 |
| $\tau=1/15$ | 7 | $+0.000490$ | $+0.007603$ | 0.803445 |
| $\tau=1/12$ | 3 | $-0.000723$ | $+0.015957$ | 0.797830 |
| $\tau=1/12$ | 4 | $-0.000428$ | $+0.011569$ | 0.798228 |
| $\tau=1/12$ | 7 | $+0.000385$ | $+0.007420$ | 0.802754 |
| **certified triple (C)**, CPU grid | 3 | $\mathbf{-0.002535}$ | $+0.015060$ | **0.793353** |

- Failures at $v=4/5$ also occur with Pinch 1 **strictly** satisfied, for example $\lambda_{\max}=0.7984$ with $\varepsilon(1/15)<0$. So this is an open region, not a boundary artefact.
- The GPU found **no** configuration below $G^*$ at $\tau=1/12$. Its best is $+0.00742$, compared with the archived $G^*=0.004117$, which needs a heavy cluster of four coincident rays. The adversary did not reach $G^*$, so this test of claim (2) is weak.
- The L4 ran for 46 minutes (0.71 credits) and was then removed.

[Finalists](out/finalists.json) · [Log](out/finalists.log)

## What the Pinch-1 route can and cannot give

- **$v=4/5$ is not reachable** from Pinch 1 alone. The Q-free rank-1 threshold is strictly below $4/5$ (float minimum 0.79335).
- **For N22 the relevant level is $v=3/4$.** There every configuration found has $\varepsilon(1/12)\ge$ +0.00742 (float). The archived extremal value is $G^*\approx0.004117$.
- **Proof status at $3/4$:**
  - The pair lemma (P′) settles every configuration with some pair overlap $\le7/16$.
  - In the coplanar case the problem reduces exactly to at most three points. The face lemma does this: if a tetrahedron with unit-vector vertices contains the origin, some face lies within $1/3$ of it.
  - In that reduced case, take a triangle whose closest point to the origin lies inside it at height $h\le3/5$. The anti-aligned triangle $T$ alone wins at $3/4$ whenever every $\lambda_a\le5/12$, because label $a$ nets $\tfrac1{12}-\lambda_a\bigl(1-\sqrt{1-h^2}\bigr)\ge\tfrac1{12}-\tfrac{\lambda_a}5\ge0$.
  - **Open, coplanar:** triangles with some $\lambda_a>5/12$ and all pair overlaps $>7/16$. These need mixtures of $T$ with normal-plus-pair bases.
  - **Open, general:** the non-coplanar lift.

## Bridge to general $e_i\in[0,1/2]$ (brief analysis)

The full cost is $Y_i=a_iK_i+b_iv_iv_i^*$ with $a_i=s_ie_i$ and $b_i=s_i(1-2e_i)\ge0$, where $K_i=I-q_iq_i^*$ and $v_i\perp q_i$.

- **Exact condition for a mixture.** A mixture $N$ beats every such cost, for all $e$ and $s$, if and only if **both** linear conditions hold for every $i$:
  $$\text{(iso)}\quad\langle q_i\rvert N_i\lvert q_i\rangle\ge(1-2\tau)\,\mathrm{tr}N_i,\qquad\text{(rank-1)}\quad\langle v_i\rvert N_i\lvert v_i\rangle\le\tau\,\mathrm{tr}N_i .$$
  This follows from minimax over the two-dimensional cone in $(a_i,b_i)$: the payoff is $a_i(2\tau\,\mathrm{tr}N_i-\mathrm{tr}K_iN_i)+b_i(\tau\,\mathrm{tr}N_i-\langle v_i\rvert N_i\lvert v_i\rangle)$.
- **Why the endpoint theorems do not combine.** An isotropic theorem gives a mixture $N^{\rm iso}$ satisfying (iso). A rank-1 theorem gives a mixture $N^{\rm r1}$ satisfying (rank-1). A convex combination $\theta N^{\rm r1}+(1-\theta)N^{\rm iso}$ works only if one **global** $\theta$ satisfies, for every $i$,
  $$\theta\,\alpha_i^{\rm r1}+(1-\theta)\,\alpha_i^{\rm iso}\ge0,\qquad \theta\,\beta_i^{\rm r1}+(1-\theta)\,\beta_i^{\rm iso}\ge0 .$$
  Here $\alpha$ and $\beta$ are the slacks of (rank-1) and (iso) for each endpoint mixture.
- **The extra inequality needed.** A bound on each endpoint mixture's violation of the other condition, of the form $-\beta_i^{\rm r1}\le C\,\beta_i^{\rm iso}$ and $-\alpha_i^{\rm iso}\le C\,\alpha_i^{\rm r1}$ uniformly in $i$, with one constant $C$. With such a $C$, $\theta=1/2$ works.
- **What the hypothesis gives.** $S(w)+V(w)\preceq I$ controls only the weighted sums $\sum_iw_i\langle q_i\rvert\cdot\lvert q_i\rangle$ and $\sum_iw_i\langle v_i\rvert\cdot\lvert v_i\rangle$, not per-label slacks. So this inequality does not follow from it.
- **Float corroboration.** The archived mixed-$e$ minimum, $0.00257$, lies below both endpoint minima.
- **Conclusion.** A bridge argument must build **one** mixture satisfying (iso) and (rank-1) together. It cannot stitch the two endpoint theorems.

## Reproduction

```sh
D="$PWD/try/qutrit-rank1-dual-proof"
(cd /tmp && python3 -IS "$D/verify_rank1_dual.py")             # exact; 8 mutations
cd "$D"
python3 rank1.py                                                # float sanity table
python3 build_rank1.py 24                                       # float proposer of rank1_certificates.json
for t in 0.0666666666666667 0.0833333333333333; do for n in 3 4 7; do
  python3 gpu_adversary.py $t $n 2048 1200 out/gpu_t${t:0:6}_n$n.json 1; done; done   # CUDA
python3 finalists.py out/finalists.json out/gpu_t*.json         # CPU SDP re-solve
```
