# Unrestricted ququart projective simulation at 121/200

**Exact computer-assisted theorem.** Every finite POVM on $\mathbb C^4$ becomes projectively simulable after depolarisation to visibility

$$\boxed{v_4\ \ge\ \tfrac{121}{200}=0.605}.$$

The previous certified floor was $3/5$ (`paper/universal-bounds/main.tex`, §6). Ranks, labels and the number of outcomes are unrestricted. The only new input is the exact qutrit theorem $v_3\ge 763/1000$ ([proof](../qutrit-residual-compression/Result.md)). The proof uses it as a black box, and the replay re-runs it.

**Not reached:** the requested target of $0.63$–$0.68$. The float diagnostics below locate the obstruction in the old $d=4$ ternary simulator ($w\approx0.55804$), not in the planted ray.

## Replay (exact, standard library only)

From this directory:

~~~sh
D="$PWD"
Q="$D/../qutrit-residual-compression"
cd "$(mktemp -d)"
python3 -IS "$D/verify_ququart_lift.pyz" "$Q/replay.py" "$Q/v763.gz"
python3 -IS "$D/mutations.py" "$D/verify_ququart_lift.pyz" "$Q/replay.py" "$Q/v763.gz"
(cd "$D" && shasum -a 256 -c SHA256SUMS)
~~~

The archive took 28.5 s. It ends with `Unrestricted ququart projective simulability certified at 121/200.` ([replay.log](replay.log)). In order, it does the following:

1. It checks the SHA-256 of the qutrit dependency against pinned values: `replay.py` `68b53043…d012e` and `v763.gz` `d20fb49e…5077c`. It then runs `python3 -IS replay.py v763.gz 763/1000` and requires `PASS`.
2. It reruns the positivity boxes of the unchanged $d=4$ ternary simulator (Lemma starpos4: 30/33/63/3 leaves). That call also prints the old weaker bound 5669/10000, which is not used.
3. It checks the small-$m$ polar tail at $v=121/200$ for $m\le 41/100$, with $A=1155/10000$, $B=142/10000$ and $r=1334783/500000\ge\sqrt{563/79}$. The surplus is $\ge 918435183598249/403971438850680000>0$.
4. It verifies 17 exact band tables covering $[41/100,1]$.

[Mutations](mutations.log): 9 of 9 rejected. They are: a deleted band; all node constants lowered by $10^{-4}$ in the tightest band; that band without the new planted term; that band with $v_3=7/10$; a band claimed at $v+1/100$; $v_3=777/1000$ (uncertified); $\mu>0$; small-tail $m_0$ raised by $1/20$; and `v763.gz` with one byte appended.

Archive SHA-256: `a78d027d57c03c5ccfcd74bcf3d5ad8195c584b054a522747bfba9265f73b548`. All files are listed in [SHA256SUMS](SHA256SUMS).

## What changed relative to main.tex §6

The text below names only the changes. Everything else is Lemma binary4, Lemma starpos4/star4, Prop star4, Prop small4 and Prop sum4 with $v=121/200$, $\alpha=(1-v)/4=79/800$ and $R=(1-3\alpha)/\alpha=563/79$.

**Planted ray with general $v_3$ (Prop. plant).** On $Q=I-P_i$, simulate $4p_jQP_jQ$ at $v_3=763/1000$. Put $b=(1-v_3)/3=79/1000$ and $K=(1+2v_3)/3=842/1000$. Then

$$\Gamma_i=\alpha s_i+4\sum_{j\ne i}p_j\Big[(\alpha-b)(1-x_{ij})s_j+(b-Kx_{ij})a_{ji}\Big],\qquad \sum_ip_i\Gamma_i=K\Big(1-\tfrac vK-\Theta\Big).$$

The average uses $\sum_{i}p_i(1-x_{ij})=\tfrac34$ over $i\ne j$, $\sum_{i,j}p_ip_ja_{ji}=\tfrac14$ and $1-2b=K$. At $v_3=7/10$ and $v=3/5$ this reduces to (eq:plant).

- The new term $(\alpha-b)(1-x)s_j$ is $\ge0$ iff $v\le(4v_3-1)/3=0.684$. The verifier asserts this inequality and keeps the term.
- In the pair inequality it adds $\tfrac43(\alpha-b)(1-x)(\lambda_is_j+\lambda_js_i)$. This term is multilinear in $(p_i,s_i,p_j,s_j)$, so node checks still suffice.
- The $\gamma$ term becomes $\gamma(1-v/K-\Theta)=(\gamma/K)\sum_ip_i\Gamma_i$. Its row contribution is $\gamma(1-v/K)$.
- Float check, independent of the verifier: [check_plant.py](check_plant.py) simulates the planted strategy on 200 random contact tuples. The maximum error is $5.7\cdot10^{-14}$.

**Code.** [verify4.py](verify4.py) is `transfer.py` from `paper/verifiers/free-mass-cover/ququart/transfer/verify_transfer.pyz` with the edits marked `GEN`.

- The constants $1/10$ and $4/5$ become $b$ and $K$.
- The optional `extra` term is added, and the small tail is parameterised.
- Each table carries its own `v3` field. The verifier refuses any `v3` above the certified 763/1000.
- `pair_tools.py`, `star_reference.py` and `star_base.py` are byte-identical copies from the same archive.
- Control: verify4 at $(v,v_3)=(3/5,7/10)$ reproduces the archived band counts exactly, for example 14237, 28330 and 10772 pair polynomials. The original archive was re-run from an empty directory and still certifies 3/5 in 31 s ([baseline/baseline_replay.log](baseline/baseline_replay.log)).

## Tables (exact; fit by FLOAT LP)

All 17 bands use rule $r=1$ ("cheap"), grid $p\in\tfrac1{32}\mathbb Z\cap[0,\tfrac14]$ and 6–7 geometric $s$-knots up to $R\,m_+$, with `spread` and `eigen` enabled.

| band | θ (eta) | float LP margin |
|---|---|---|
| [41/100, 23/50], [23/50, 51/100], [51/100, 14/25], [14/25, 61/100] | 0.19, 0.13, 0.10, 0.035 | 1.0e-3 (cap) |
| [61/100, 33/50], [33/50, 71/100], [71/100, 3/4] | 0, 0, 0.027 | 9.0e-4, 6.6e-4, 4.4e-4 |
| [3/4, 4/5], [4/5, 41/50] | 0.069, 0.342 | 8.8e-5, 2.4e-5 |
| [41/50, 17/20] (7 s-knots) | 1 | **4.8e-6** (tightest) |
| [17/20, 22/25], [22/25, 91/100] | 1 | 2.4e-5, 6.0e-5 |
| [9/10, 23/25] … [49/50, 1] (5 bands) | 1 | 1.3e-4 → 1.95e-4 |

The tables come from [fit4.py](fit4.py), a float HiGHS LP written for this folder because no fitter is archived. Every inequality of verify4 is linear in the node values, $\mu$, $\nu$, $\gamma$, θ and β. Pair cubics are imposed through Bernstein coefficients on two halves of each exact vertex interval. [cover.py](cover.py) picks the bands greedily and keeps only those that `python3 -IS verify4` accepts.

## Stage 0 (FLOAT): changing only $v_3$

The LP margin $t$ uses the same grids throughout (6 s-knots, 8 p-knots, bands of width 0.02, best of θ and β). A positive $t$ means a candidate table exists.

| $v_4$ | [.30,.32] | [.45,.47] | [.60,.62] | [.75,.77] | [.88,.90] | [.97,1] |
|---|---|---|---|---|---|---|
| 0.600 | | | | +7.3e-4 | +6.6e-4 | +9.8e-4 |
| 0.605 | | | | +3.5e-4 | +1.1e-4 | +3.4e-4 |
| 0.610 | | | | −7.4e-5 | −4.8e-4 | −3.6e-4 |
| 0.615 | | | | −5.7e-4 | −1.2e-3 | −1.1e-3 |
| 0.62 | +1e-3 | +9.2e-4 | +2.1e-4 | −1.1e-3 | −1.9e-3 | −1.9e-3 |
| 0.64 | +7.8e-4 | −2.0e-4 | −1.7e-3 | −3.6e-3 | −5.0e-3 | −4.9e-3 |
| 0.66 | −3.0e-4 | −2.1e-3 | −4.3e-3 | −6.2e-3 | −7.5e-3 | −7.9e-3 |
| 0.68 | −2.2e-3 | −4.5e-3 | −6.9e-3 | −8.8e-3 | −1.0e-2 | −1.1e-2 |

Narrower bands at 0.61 still fail: $[0.88,0.89]$ gives $-4.1\cdot10^{-4}$ and $[0.97,1]$ gives $-3.5\cdot10^{-4}$, with 7 s-knots. At $v=3/5$ the old $v_3=7/10$ gives $-4.5\cdot10^{-5}$ on $[0.88,0.90]$, against $+6.6\cdot10^{-4}$ with 763/1000. The new $v_3$ therefore does carry the upper bands. All raw probes are in [probes.log](probes.log).

Small-$m$ tail (float optimum of $A,B$): $m_0=0.431, 0.404, 0.378, 0.352, 0.328, 0.304, 0.280, 0.258, 0.236$ for $v=0.60, 0.61, \dots, 0.68$. **The tail is not the bottleneck.**

**Free ceiling $v_4^{(0)}\in(0.605,0.61)$ (float).** It is limited by the upper bands $m\gtrsim0.75$.

**The "0.684" in the brief is not a ceiling.** $(4v_3-1)/3$ is only the point where the $(\alpha-b)(1-x)s_j$ term changes sign. On its own the planted ray has average surplus $K(1-v/K-\Theta)$. This is negative whenever $\Theta>1-v/K$, which is about 0.25 at $v=0.63$. Overlapping frames reach that, and there the ternary simulator has to compensate.

## Stage 1 (FLOAT diagnostic only, not executed)

Shift the raw simulator visibility artificially by $\Delta w$, keeping all other simulator data. This is a sensitivity probe, not a valid simulator.

| Δw | 0.62 [.88,.90] / [.97,1] | 0.63 | 0.64 | 0.66 |
|---|---|---|---|---|
| +0.02 | +3.7e-4 / +6.8e-4 | −8.1e-4 / −7.0e-4 | | |
| +0.05 | | | +1e-3 / +1e-3 | −5.9e-4 / −1.2e-3 |

So $v_4^{(0)}\approx0.607+0.8\,\Delta w$. Reaching 0.65 needs $\Delta w\approx+0.05$, that is $w\approx0.61$. For comparison, the $d=3$ upgrade (`../qutrit-star-exact-0715/`) used a 291-dimensional exact depolarisation nullspace and a degree-7 Gram-SOS. It gained $\Delta w\approx+0.010$–$0.013$ ($0.663\to0.673/0.676$), and its sampled-PSD ceiling was $+0.022$. If $d=4$ behaves similarly, the projection is $v_4\approx0.615$–$0.625$, below 0.65.

The upgrade would need a new $d=4$ moment engine for isotropic measures on $\mathbb C^4$, a Gram-SOS class on the three-dimensional span, and the spare-line constraint $l_X\ge\kappa D$. That is a multi-session project and was not started here.

## Files

- `verify_ququart_lift.pyz`: the proof. It contains the driver, `verify4.py`, the copied helpers and `bands/` (17 JSON).
- `verify4.py`, `pair_tools.py`, `star_reference.py`, `star_base.py`: the verifier sources.
- `build_replay.py`: builds the archive with `python3 build_replay.py 121/200 41/100 1155/10000 142/10000 1334783/500000 bands605 verify_ququart_lift.pyz`.
- `mutations.py`, `mutations.log`: negative controls.
- `fit4.py`, `cover.py`, `probe.py`, `probes.log`, `run605*/cover.log`: float search, not part of the proof. They used the HiGHS solver from scipy 1.18.1 with one thread.
- `check_plant.py`: float test of the planted-ray identity.
- `baseline/`: unmodified copy of the 3/5 archive and its replay log.

## Limits

- The programs prove the polynomial inequalities only. The reductions are the hand arguments of `main.tex` §2 and §6, plus the planted-ray generalisation above. They have not been formalised or refereed.
- The $v_3\ge763/1000$ input inherits the status of its own proof.
