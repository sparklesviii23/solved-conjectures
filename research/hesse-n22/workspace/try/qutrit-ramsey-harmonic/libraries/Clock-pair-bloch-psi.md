# Planted ray + antipodal Bloch pair: the bound Psi and its induced visibility

**Bottom line.** The bound is correct and cheap, but it is weak. On isotropic Hesse it gives exactly
\((1+\sqrt3)/4\approx0.68301\) (kernel rays alone: \((3+\sqrt6)/8\approx0.68119\)), not \(3/4\).
Every adversarial search converged to isotropic Hesse and nothing went below \((1+\sqrt3)/4\) (float numerics).
The only general lower bound proved here is \(v_{\rm Bloch}\ge 1/(1+2m)\ge1/3\).
The numerical infimum \(0.68301\) is below the archived unrestricted floor \(177/250=0.708\), so this test cannot by itself reach \(3/4\).

## Definitions used

Archive conventions (they agree with the brief; checked against `qutrit-clock-rounding/Result.md`, `global-door/Sharp-qutrit-isotropic.md`, `qutrit-moment-profile/moments/shared_tuple.py`).
Contact tuple: unit rays \(\psi_a\), weights \(c_a>0\), \(\sum_a c_aP_a=I_3\), PSD costs \(A_a\) with \(A_a\psi_a=0\), \(s_a=\operatorname{tr}A_a\) (archive normalisation \(\sum c_as_a=3\); \(v_{\rm Bloch}\) is invariant under common scaling of the costs).
With \(\alpha=(1-v)/3\), a basis \((u_r)\) with labels \((a_r)\) passes at \(v\) iff \(\sum_r[\alpha s_{a_r}-\langle u_r,A_{a_r}u_r\rangle]\ge0\); \(\varphi(u)=\max_a(\alpha s_a-\langle u,A_au\rangle)\).
Sanity check: for \(A=(I-P)/2\) this gives \(v=(\sum_r f_r-1)/2\) with \(f_r\) the assigned fidelities, and the float maximum over all \(u\) reproduces \(t_3=(1+4\cos(\pi/9))/6=0.793128\) on Hesse.

\(\Psi(u)=\varphi(u)+\max_{x\perp x_\perp\in u^\perp}[\varphi(x)+\varphi(x_\perp)]\).
Closed form: let \(\Pi=I-|u\rangle\langle u|\), \(B_j=\Pi A_j\Pi\), \(M=B_j-B_k\), \(D_{jk}=2\operatorname{tr}M^2-(\operatorname{tr}M)^2\) (squared eigenvalue gap of \(M\) on the plane). For labels \((a;j,k)\)
\[
 \mathrm{cost}(u;a,j,k)=\langle u,A_au\rangle+\tfrac12(\operatorname{tr}B_j+\operatorname{tr}B_k)-\tfrac12\sqrt{D_{jk}},\qquad
 v(u;a,j,k)=1-\frac{3\,\mathrm{cost}}{s_a+s_j+s_k}.
\]
\(v_{\rm Bloch}=\max\) of \(v(u;a,j,k)\) over all label triples and over \(u\in\{\psi_i\}\cup\{n_{ij}\}\), \(n_{ij}\perp\psi_i,\psi_j\). Because \(\Psi\) is piecewise linear in \(\alpha\), no bisection is needed.
\(\max_u\Psi(u)\) over **all** unit \(u\) is the exact dual value; only the restriction of \(u\) to the finite set loses anything.

## Results

| Tuple | rays only | rays + pair normals | true \(v\) (float local max over all \(u\)) | status |
|---|---|---|---|---|
| Hesse, isotropic \((I-P_i)/2\) | \((3+\sqrt6)/8=0.681186\) | \((1+\sqrt3)/4=0.683013\) | 0.793128 | **exact** (first two columns) |
| Hesse, covariant anisotropic, \(e=0\) | \(1/2+\sqrt3/4=0.933013\) | \(1\) | | **exact** |
| \(e=1/10\) | \(19/40+\sqrt{99/800}=0.826781\) | same | | **exact** |
| \(e=1/4\) | \(5/16+\sqrt{27/128}=0.771779\) | same | | **exact** |
| \(e=2/5\) | \(7/20+\sqrt{27/200}=0.717423\) | same | | **exact** |
| \(e=3/5\) | \(7/20+\sqrt{57}/20=0.727492\) | \(2/5+\sqrt3/5=0.746410\) | | **exact** |
| \(e=3/4\) | \(5/16+\sqrt{33/128}=0.820252\) | \(5/8+\sqrt3/8=0.841506\) | | **exact** |
| \(e=9/10\) | \(0.925961\) | \(17/20+\sqrt3/20=0.936603\) | | **exact** |
| \(e=1\) | \(1\) | \(1\) | | **exact** |
| Hesse, isotropic, traces \((1,2,3)\times3\) | | \(5/8+\sqrt{27/800}=0.808712\) | | **exact** |
| Hesse rays, arbitrary traces (isotropic), minimised | | 0.683013, minimiser = equal traces | | float (CMA-ES, 4 seeds) |
| Hesse rays, arbitrary complementary costs, minimised | | 0.683013, minimiser = isotropic equal traces | 0.79313 | float (CMA-ES, 4 seeds) |
| \(m=63/100\) tuple (`shared_tuple.py`) | \(0.761391048962\) | \(0.799356857759\) | 0.838515 | **interval** (outward-rounded, width \(<10^{-12}\)); last column float |
| `record_frame.npy`, weights 1/3, isotropic | 0.928669 | 0.930725 | 0.950309 | float |
| Adversarial, 9 labels, isotropic costs of free trace | 0.6811862178 (own run) | 0.6830127019 | 0.793128 | float |
| Adversarial, 9 or 10 labels, free weights/traces/costs | 0.6896 (not converged) | 0.68310, 0.68330, 0.68332, 0.68334, 0.68357, 0.68395 (10 labels); two runs stuck at 0.719, 0.721 | 0.7932–0.7945 | float |
| Adversarial, 4 / 6 / 12 labels (one run each) | | 0.8282 / 0.7650 / 0.7158 | 0.890 / 0.843 / 0.812 | float, not converged |

Covariant anisotropic Hesse cost: \(A_i=e\,|a_i\rangle\langle a_i|+(1-e)|b_i\rangle\langle b_i|\), \(a_i\) the coordinate axis missing from \(\psi_i=(0,1,-\omega^k)/\sqrt2\) (shifted), \(b_i=(0,1,\omega^k)/\sqrt2\); \(e=1/2\) is isotropic. Within this family \(e=1/2\) is the worst sampled value.

**Infimum found (float): \(0.683012701900\), equal to \((1+\sqrt3)/4\) to \(10^{-11}\), attained at isotropic equal-trace equal-weight Hesse.**
Runs with free costs from random starts ended at \(0.6833\) with weights within 0.004 of 1/3, traces within 0.007 of 1, squared overlaps in \([0.248,0.251]\); they were still descending toward Hesse at the evaluation cap. No run produced a value below \((1+\sqrt3)/4\).
This is evidence, not a proof, that \(\inf v_{\rm Bloch}=(1+\sqrt3)/4\). Rays only: the corresponding evidence points to \((3+\sqrt6)/8\).

## Proofs

**Hesse, isotropic (exact; `verify_bloch.py` part A enumerates all 45 directions and 729 triples in \(\mathbb Q(\sqrt{-3})\) with exact surd comparison).**
With \(A=(I-P)/2\), \(v=(\sum f-1)/2\). For a direction \(u\) let \(q_j=\operatorname{tr}\Pi P_j\), \(g_{jk}=\operatorname{tr}(\Pi P_j\Pi P_k)\). The best antipodal pair for labels \((j,k)\) has fidelity sum \((q_j+q_k)/2+\sqrt{(q_j+q_k)^2/4-g_{jk}}\).
*Kernel ray \(u=\psi_i\):* planted fidelity 1; \(q_j=3/4\); \(g_{jk}=5/16-2\operatorname{Re}\operatorname{tr}(P_jP_iP_k)\in\{3/16,\,9/16\}\) because Hesse triple products have real part \(1/16\) or \(-1/8\). So the pair gives \(3/4+\sqrt6/4\), \(\sum f=(7+\sqrt6)/4\), \(v=(3+\sqrt6)/8\). Any other planted label loses \(3/4\) and cannot win.
*Pair normal \(u=n_{ij}\):* it is orthogonal to three rays (a Hesse line) and has fidelity \(1/2\) with the other six. In the plane the three rays are a trine (\(q=1,g=1/4\)): pair \(1+\sqrt3/2\). \(\sum f=(3+\sqrt3)/2\), \(v=(1+\sqrt3)/4\). Pairs using an out-of-plane ray have sum at most \(3/2\).
Hence \(v_{\rm Bloch}({\rm Hesse})=(1+\sqrt3)/4<3/4<t_3\).

**The brief's claim is false as stated.** \(\max_i\Psi(\psi_i)\) changes sign at \((3+\sqrt6)/8\approx0.6812\), not at \(3/4\). The number \(3/4\) appears only if the orthogonality of \(x\) and \(x_\perp\) is dropped: every other ray has squared norm exactly \(3/4\) in \(\psi_i^\perp\), so \(\varphi(\psi_i)+2\max_{x\in\psi_i^\perp}\varphi(x)\ge0\) iff \(v\le 3/4\) (exact, part A4). That expression is an upper relaxation, not a basis.

**Elementary general bound (exact, hand proof).** Normalise \(\sum_ac_as_a=3\), \(m=\min_as_a\le1\). Then \(v_{\rm Bloch}\ge1/(1+2m)\ge1/3\), using kernel rays only.
Proof. Fix \(j\) with \(s_j=m\). For \(u=\psi_a\) take labels \((a;j,j)\): \(D_{jj}=0\) and the cost is \(\operatorname{tr}B_j=m-p_{aj}\), \(p_{aj}=\langle\psi_a,A_j\psi_a\rangle\). The triple passes iff \(\alpha(s_a+2m)\ge m-p_{aj}\). Average over \(a\) with probabilities \(c_a/3\): \(\sum_a(c_a/3)s_a=1\) and \(\sum_a(c_a/3)p_{aj}=m/3\) by tightness. So some \(a\) passes whenever \(\alpha(1+2m)\ge2m/3\), i.e. \(v\le1/(1+2m)\). ∎
This uses none of the Bloch-sphere gain \(\sqrt{D}\); the gap between \(1/3\) and the numerical \(0.683\) is open. I found no clean proof of the conjectured sharp value.

## Limits

- "Exact" covers only Hesse rows; "interval" only the \(m=63/100\) tuple. Everything else is double-precision.
- The adversarial search is CMA-ES (popsize 30, 60k–120k evaluations, 13 runs for rays+normals, 3 for rays only) over isometry-parametrised frames with free 2×2 PSD costs. It is not exhaustive: two 9-label runs stalled near 0.72, and 4/6/12-label runs were single unconverged runs. Degenerate limits (weights to 0, coincident rays, vanishing traces) were reached by some runs and gave larger values, but were not searched systematically.
- "True \(v\)" columns are Nelder–Mead local maxima of the same closed form over all \(u\): lower estimates of the exact projective value, float only.
- Pair normals help on Hesse by only 0.0018. The loss against \(t_3\) is structural: optimal Hesse bases contain neither a kernel ray nor a pair normal.
- Consequence for the programme: since isotropic Hesse itself fails this test above 0.6830, a planted-ray/pair-normal direction set cannot certify 3/4 or beat the 0.708 floor. A richer direction set would be needed (for Hesse, the flat phase-aligned vector of the clock-rounding note).

## Files

- `bloch_psi.py` — float implementation and fixtures. `uv run --no-project --with numpy --with scipy python3 bloch_psi.py`
- `verify_bloch.py` — exact / interval checks. `python3 -IS verify_bloch.py` (about 13 s)
- `adversary.py`, `inspect_adv.py`, `hesse_mixed.py` — searches (need `--with cma`); outputs `adv_b1.json`, `adv_b2.json`, `adv_rayonly.json`, `hesse_mixed.json` and the matching `.log` files.
