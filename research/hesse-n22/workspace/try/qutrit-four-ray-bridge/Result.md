# The four-ray bridge: truth test and an exact obstruction

**Target.** Open Quantum Problems N22, sub-target 2: unrestricted qutrit projective simulability $v_3\ge 3/4$, through
the seven-ray reduction (Statement 1 → Statement 2 → N22, [reduction](../qutrit-seven-ray-universal-075/Result.md)).
The question here: can Statement 2 be proved using only **four** of the available labels?

**Labels.** **exact** means checked by the standalone, standard-library verifier `verify_bridge.py`, run as `python3 -IS`
from `/tmp`, with 8 injected mutations that it must reject. **float** means Clarabel interior-point solves and
derivative-free searches in double precision. One argument below is a **pen-and-paper proof sketch**, labelled as such:
no script checks it. All computation ran in the project's Quadrillion workspace (CPU environment, 8 cores, Python 3.12.15,
NumPy, SciPy, Clarabel 0.11.1, CVXPY). No existing folder in `try/` was modified.

## Plain-English verdict

1. **No counterexample was found.** On 348 admissible geometries, at least one four-label subset always locks every
   cost at $3/4$. These are the 261 archived geometries plus 88 adversarial search endpoints. The search ran 64
   adversarial starts over seven-ray sets with $\kappa^*\le2$ and 24 over nine-ray Parseval frames. The lowest
   best-subset slack found is **+0.003723**, at Two-Trine $x=0.2$ with an axial seventh ray. Under the rules of the
   brief this is Branch A.
2. **The proposed proof route is dead, exactly.** That route was: extract a four-subset with small conditioning, then
   lock it. Every four-subset of Hesse has $\kappa^*\ge3.73205$, and Hesse minus any two rays is admissible. Yet an
   explicit four-ray set with $\kappa^*\le2.704$ does **not** lock at $3/4$. No conditioning threshold can do both jobs.
3. **The universal four-ray threshold is far below $2+\sqrt3$ (float).** Every adversarial optimum at every tested
   $\kappa$ is the same reducible degeneracy $R(h)$: one ray orthogonal to three coplanar qubit rays whose Bloch vectors
   form a symmetric cone. Along that family the lock fails exactly beyond $h^*=0.44120$, i.e.
   $\kappa_4^*\approx2.5791$. The archive's "120/120 random sets with $\kappa\le3$ pass" was an artefact of random
   sampling.
4. **Excluding the degeneracy is not enough.** Requiring every triple determinant $D_T\ge\delta$ still leaves
   irreducible four-ray failures for $\delta\le0.3$ at $\kappa^*\le2+\sqrt3$ (float). At $\delta=3/8$, the Hesse value,
   no failure was found (min slack +0.000264). But 219 of the 348 admissible geometries contain no quartet meeting that
   stricter condition. So the simple box condition $\{\kappa^*\le2+\sqrt3,\ D_T\ge3/8\}$ cannot be extracted either.
5. **Five rays do not rescue the conditioning route (float).** The five-ray threshold lies between $8/3$ and $3$. Over
   seven-ray $\kappa^*\le2$ sets, the min over five-subsets of $\kappa^*$ reaches **2.8167**, above Hesse's $8/3$.
6. **Status.** There is no proof of $v_3\ge3/4$ and no complete roadmap. What remains is a four-ray conjecture with a
   sharp numerical picture: the only obstruction found at small $\kappa$ is reducible, and irreducible failures need
   $D_T\lesssim0.3$. Any proof must use a two-parameter condition, conditioning together with irreducibility, and must
   pair it with an extraction lemma for that same condition. Neither exists yet.

## Exact results

`verify_bridge.py` works in the field $\mathbb Q(\omega)$, $\omega=e^{2\pi i/3}$. This field contains the Hesse rays and
is dense in $\mathbb C$. A number is stored as $a+b\omega$ with Fractions $a,b$.

**(H) Hesse forces large conditioning.** Every one of the 126 four-subsets $F$ of the Hesse SIC satisfies
$\kappa^*(F)\ge74641/20000=3.73205$. The verifier builds the nine Hesse rays itself. For each $F$ it reads PSD
matrices $X=\sum xx^*$ and $Y=\sum yy^*$, computes the exact largest $s$ with $q^*(sX)q\le q^*Yq$ for all $q\in F$, and
checks $s\,\mathrm{tr}X/\mathrm{tr}Y\ge3.73205$. This bounds $\kappa^*$ because, for every witness $S=\sum w_iP_i$,
$\lambda_{\min}(S)\,\mathrm{tr}(sX)\le\mathrm{tr}(sXS)\le\mathrm{tr}(YS)\le\lambda_{\max}(S)\,\mathrm{tr}Y$.
The smallest certified bound is $3.732050786$, against $2+\sqrt3=3.732050808$.

**(A) Hesse seven-subsets are admissible.** For all 36 ways to delete two rays, equal weights give
$\tfrac32I\preceq S\preceq3I$ exactly, checked by principal minors. Hence $\kappa^*\le2$, and every quartet of such a
set has $\kappa^*\ge3.73205$ by (H).

**(F) A well-conditioned quartet that does not lock.** Define
$$R(h)=\Bigl\{e_0,\ \bigl(0,\cos\tfrac\theta2,\ \omega^k\sin\tfrac\theta2\bigr)_{k=0,1,2}\Bigr\},\qquad\cos\theta=h,$$
and let $F_0=R(0.46)$, rounded into $\mathbb Q(\omega)$.
- **Conditioning:** exact rational weights give $\mathrm{lo}\,I\prec S\prec\mathrm{hi}\,I$ by positive LDL pivots, with
  $\mathrm{hi}/\mathrm{lo}\le338/125=2.704$.
- **Costs:** $Y_i=K_iZ_iK_i$, with $K_i=(q_i^*q_i)I-q_iq_i^*$ and $Z_i=\sum gg^*$, so each $Y_i$ is supported on its ray's
  orthogonal plane.
- **Separation:** for each of the 20 label multisets $m=(\ell_1\le\ell_2\le\ell_3)$, a Hermitian $H_m$ and reals
  $\eta_{m,a}$ satisfy $Y_{\ell_a}-H_m-\eta_{m,a}I\succ0$ and $\mathrm{tr}H_m+\sum_a\eta_{m,a}>\sum_as_{\ell_a}/12$.
- **Conclusion:** every labelled orthonormal basis on these four labels has strictly negative payoff
  $\sum_a[s_{\ell_a}/12-u_a^*Y_{\ell_a}u_a]$. A four-label lock would produce a basis with nonnegative payoff, so the
  lock fails at $v=3/4$. The minimum normalised gap is $1.985\times10^{-3}$.

The raw Stage 1 optimum at $\kappa\le3$ gives a second certificate, `out/bridge_certificates_k3.json`, with
$\kappa^*\le749/250$ and gap $6.47\times10^{-3}$. It was verified the same way on Quadrillion.

**Exact consequence.** Take any rule "every admissible seven-ray set has a quartet with $\kappa^*\le K$, and every
quartet with $\kappa^*\le K$ locks". By (A) and (H) it needs $K\ge3.73205$. By (F) it then fails for
$F_0$, which has $\kappa^*\le2.704$. Hesse quartets themselves do lock (float slack $+0.007871$). So this refutes the
**conditioning-only condition**, not the four-ray idea.

Replay: [verification log](out/verification.log). SHA-256: `verify_bridge.py` `69680bc2…cea85`,
`bridge_certificates.json` `564d3370…31c5`.

## Proof sketch: reducible admissible sets always contain a $\kappa^*\le2$ quartet

This is pen and paper. It is not exact and not float.

Let an admissible seven-ray set be reducible: every ray is $e_0$ or lies in $e_0^\perp\cong\mathbb C^2$. Write the qubit
rays by their Bloch vectors $n_j$.
1. $\kappa^*\le2$ forces the qubit block to satisfy $(1+|m|)/(1-|m|)\le2$, i.e. $|m|\le1/3$, for some convex combination
   $m$ of the $n_j$. By Carathéodory, $m$ lies in a simplex $T$ spanned by at most four of the $n_j$.
2. If $0\notin T$, the point of $T$ nearest the origin lies on a face and has norm $\le|m|\le1/3$.
3. If $0\in T$, let face $f$ be at distance $d_f$ from the origin, and $h_f$ the height of the opposite vertex. That
   vertex is a unit vector, so $h_f\le1+d_f$. The barycentric coordinates of the origin are $\lambda_f=d_f/h_f$, and
   they sum to 1. If every $d_f>1/3$, then every $\lambda_f>1/4$, a contradiction. So some face has a point of norm
   $\le1/3$.
4. In every case some triple has a convex combination of norm $\le1/3$. That triple plus $e_0$ is a quartet with
   $\kappa^*\le2$.

On this stratum the four-ray question therefore reduces to "quartets with $\kappa^*\le2$ lock". That holds in float,
with slack $\ge+0.0095$ along $R(h)$, but is **not proved**.

## Stage 1 tables (all float)

`eps4` is the optimal common margin of the unrestricted four-label lock SDP at $\tau=1/12$. It comes from `lock.py`, an
unchanged copy of `../qutrit-dual-game-k7/lock.py`. `eps4>0` means the labels lock every cost at $v=3/4$. The searches
use an exact chart: $q_i\propto\mathrm{diag}(1,a,b)f_i$, with $\{f_i\}$ the columns of a Parseval coisometry and
$a,b\in[1,\sqrt\kappa]$. Then $\kappa^*\le\kappa$ by construction, and every set with a positive witness is reachable.
The optimizer is a (1+1)-evolution strategy with the 1/5 rule. For min-max objectives it aborts a candidate as soon as
one subset beats the incumbent.

### Archived geometries (reproduces the 255/255 claim)

| Group | Count | Some quartet locks | Worst best-quartet eps4 | min over quartets of $\kappa^*$ | max over the group of min over 5-subsets of $\kappa^*$ |
|---|---:|---:|---:|---|---:|
| Three-ray self-lock survivors | 184 | 184 | +0.007871 (Hesse seed) | 2.2535 – 3.7320 | 2.6667 |
| Two-axis finalists, deduplicated by overlap matrix | 71 | 71 | +0.006610 | 1.1968 – 3.5140 | 2.5496 |
| Triple obstruction, $\kappa^*=1.8883$ | 1 | yes | +0.013429, labels 0,2,5,6 | 3.0180 | 2.3207 |
| boundary-0, $\kappa^*=2$ | 1 | yes | +0.020276, labels 0,1,3,4 | 2.3472 | 2.0 |
| box, $\kappa^*=1.9943$ | 1 | yes | +0.007064, labels 2,4,5,6 | 3.4814 | 2.5491 |
| Two-Trine $x=0.2$ with $e_0$ | 1 | yes | +0.023195 | 2.9059 | 2.0 |
| Icosahedron, six rays | 1 | yes | +0.022847 | 3.0 | 2.0 |
| Hesse, nine rays | 1 | yes | +0.007871 | **3.7321** | **2.6667** |

The brief quoted a worst two-axis slack of +0.006058. Here the worst is +0.006610. The two numbers may come from
different deduplication of the 84 records. [Seed log](out/seeds.log)

### Q2. Single four-ray sets with $\kappa^*(F)\le\kappa$

Each row has 24 random or seeded starts of 2000 solves, plus the 4 best restarted for 6000 more solves.

| $\kappa$ | starts | min eps4 | median | failing starts | lock visibility of best |
|---:|---:|---:|---:|---:|---:|
| 2.0 | 28 | +0.009976 | +0.018556 | 0 | 0.79322 |
| 2.5 | 28 | +0.001645 | +0.013505 | 0 | 0.75703 |
| 2.6 | 28 | −0.000069 | +0.011622 | 1 | 0.74971 |
| 2.7 | 28 | −0.001638 | +0.004879 | 9 | 0.74303 |
| 2.8 | 28 | −0.003183 | +0.009409 | 11 | 0.73648 |
| 2.9 | 28 | −0.004887 | +0.009222 | 11 | 0.72928 |
| 3.0 | 28 | −0.006477 | −0.001548 | 16 | 0.72259 |
| 3.2 | 28 | −0.009404 | −0.005738 | 18 | 0.71034 |
| 3.48 | 28 | −0.013337 | −0.010070 | 22 | 0.69401 |
| $2+\sqrt3$ | 28 | −0.016620 | −0.014156 | 22 | 0.68047 |

**Every optimum is $R(h)$.** At each $\kappa\ge3$ the best set has one ray at overlap $\le10^{-3}$ with the rest, three
coplanar rays ($D_T=0$), and equal pairwise overlaps of 0.437, 0.455, 0.479 and 0.498 as $\kappa$ grows. On the family
$\kappa^*(R(h))=(1+h)/(1-h)$. A direct solve gives:

| $h$ | $\kappa^*$ | eps4 | lock visibility |
|---:|---:|---:|---:|
| 0.30 | 1.85714 | +0.011852 | 0.80153 |
| 0.35 | 2.07692 | +0.008241 | 0.78560 |
| 0.40 | 2.33333 | +0.004000 | 0.76716 |
| 0.42 | 2.44828 | +0.002117 | 0.75906 |
| 0.44 | 2.57143 | +0.000123 | 0.75053 |
| 0.46 | 2.70370 | −0.001985 | 0.74155 |
| 0.50 | 3.00000 | −0.006561 | 0.72224 |
| **root 0.44119943** | **2.57909441** | 0 | 0.750000 |

**Local optimality test.** Seeded at $R(h)$ inside the chart, Powell (up to 3000 evaluations) improves eps4 by at most
$4.6\times10^{-6}$. That is the chart boundary effect of seeding $10^{-4}$ inside. 150 random probes at each radius from
$10^{-3}$ to $0.3$ are all higher. At $\kappa\le2.5$ the family lies *below* every generic search result, e.g.
+0.009516 against +0.009976 at $\kappa=2$. So the generic search under-explores, and the family is the best candidate
minimizer found. **Float conjecture:** $\kappa_4^*=2.5791$, attained only by $R(h^*)$.

**Answer to the brief's question.** Yes: below $2+\sqrt3$ the only obstruction found by unconstrained search is the
near-flag plus three clustered qubit rays, i.e. $R(h)$. Once $D_T\ge\delta$ is imposed, irreducible failures appear for
every $\delta\le0.3$; see "Refined condition" below.

[Q2 log](out/q2.log) · [family log](out/summary.txt) · [local test](out/famlocal.log)

### Q3. Extraction bounds

| Family | Subset size | Starts | max over frames of min over subsets of $\kappa^*$ | Attained at |
|---|---:|---:|---:|---|
| 9-ray Parseval | 4 | 24 | **3.732051** | Hesse; next best 3.4812 |
| 7-ray, $\kappa^*\le2$ | 4 | 32 | **3.732050** | Hesse minus two rays, all top 5 |
| 9-ray Parseval | 5 | 16 | 2.666667 | Hesse |
| 7-ray, $\kappa^*\le2$ | 5 | 24 | **2.816660** | from a self-lock survivor seed |

Nothing exceeded $2+\sqrt3$ for quartets. For five-subsets, seven-ray sets beat Hesse's $8/3$.

### Five-ray thresholds

These minimise the five-label lock margin subject to $\kappa^*\le\kappa$, with 16 starts of 1500 solves.

| $\kappa$ | min eps5 | failing starts |
|---:|---:|---:|
| 8/3 | +0.000444 | 0 |
| 3.0 | −0.004008 | 6 |
| 3.48 | −0.010047 | 13 |

The five-ray threshold lies between 8/3 and 3, while extraction needs at least 2.8167. A five-ray conditioning route
would need $\kappa_5^*\ge2.8167$. That is not ruled out exactly, but it is very unlikely given these runs.

### Q1. Universal four-subset conjecture

| Family | Starts | Floor: min over frames of max over quartets of eps4 | Lowest five | Frames where every quartet fails |
|---|---:|---:|---|---:|
| 7-ray, $\kappa^*\le2$ (35 quartets) | 64 | **+0.003723** (Two-Trine $x=0.2$ with $e_1$) | 0.003723, 0.004448, 0.004568, 0.004633, 0.004639 | 0 |
| 9-ray Parseval (126 quartets) | 24 | **+0.007871** (Hesse) | 0.007871, 0.009944, 0.015975, 0.016779, 0.017138 | 0 |

Seeds were Hesse minus two rays, Two-Trine $x=0.2$ with three different seventh rays, Icosahedron with $e_2$, box,
boundary-0, triple obstruction, six self-lock survivors, six two-axis finalists, and the rest random. Each start had a
600 s or 9000-solve budget. The floors sit at the seeds: the ES found no descent from them. In 44 to 56 dimensions this
search is weak, so the floor is an upper estimate of the true one.

### Refined condition: $\kappa^*\le2+\sqrt3$ and $\min_TD_T\ge\delta$

The objective is eps4 plus $10\max(0,\delta-\min D_T)$. Every endpoint satisfied the constraint.

| $\delta$ | starts | min eps4 | $\min D_T$ at min | $\kappa^*$ at min | failing starts |
|---:|---:|---:|---:|---:|---:|
| 0.1 | 16 | −0.011427 | 0.1000 | 3.6611 | 14 |
| 0.2 | 16 | −0.009159 | 0.2000 | 3.7130 | 8 |
| 0.3 | 16 | −0.004501 | 0.3001 | 3.6746 | 7 |
| 0.375 | 16 + 32 | **+0.000264** | 0.3750 | 3.5059 | 0 |

The Hesse quartets have $\min D_T\in\{0,\ 3/8\}$, and the 2+2 quartets have all four $D_T=3/8$.

**Extraction check for $C^*=\{\kappa^*\le2+\sqrt3,\ \min D_T\ge3/8\}$:** only 129 of the 348 admissible geometries
contain such a quartet. The triple obstruction, for example, reaches at most $\min D_T=0.3406$. So $C^*$ is not a valid
extraction condition. [Search log](out/q2c.log) · [Extraction log](out/cstar.log)

## What this means for the roadmap

- **Closed.** Conditioning-only four-ray extraction: refuted exactly by (H), (A) and (F). Conditioning-only five-ray
  extraction: refuted in float.
- **Open, with sharpened shape.** The universal four-subset conjecture survives every test here. A proof needs a region
  $\mathcal C$ in four-ray space that satisfies three requirements:
  1. it contains Hesse 2+2, so it must allow $\kappa^*$ up to $2+\sqrt3$ when $D_T=3/8$;
  2. it excludes the irreducible failures with $D_T\le0.3$ at $\kappa^*\approx3.5$–$3.7$;
  3. every admissible seven-ray set has a quartet in it. The triple obstruction needs $\mathcal C$ to accept some quartet
     with $\min D_T\le0.34$.

  The natural candidate is a tradeoff curve $\kappa^*\le K(\min D_T)$, with $K(0)=\kappa_4^*\approx2.58$ and
  $K(3/8)\ge2+\sqrt3$.
- **Suggested next steps.**
  1. Compute $K(\delta)$ numerically, as the lock boundary over $(\kappa,\delta)$.
  2. Rerun the extraction check (`cstar.py`) against $K(\delta)$.
  3. Only if both survive, attempt an exact cover in the eight-dimensional four-ray chart, along the lines of the
     2,209-leaf cover in `../qutrit-five-complete-map/four/`.
  4. Separately, the reducible stratum reduces to "$\kappa^*\le2$ quartets lock" by the sketch above. That is a clean
     standalone target: four labels, $\kappa^*\le2$, with float margin $\ge0.0095$.
- **Not attempted.** Branch B was not triggered, since no seven-ray or nine-ray frame with all quartets failing was
  found. The rank-one dual theorem from `../qutrit-dual-penalty-pinch/` therefore remains untouched.

## Files

| File | Role |
|---|---|
| `verify_bridge.py`, `bridge_certificates.json` | **exact** verifier and certificates (H), (A), (F) |
| `out/bridge_certificates_k3.json` | earlier exact certificate for (F) at $\kappa^*\le749/250$ |
| `build_certs.py` | float proposer of the certificates (CVXPY and Clarabel) |
| `bridge.py`, `lock.py`, `stage1.py` | lock and $\kappa^*$ SDPs, charts, ES driver (`seeds`, `q1`, `q2`, `q3`, `polish`) |
| `family.py`, `famseed.py`, `famlocal.py` | the $R(h)$ family, its root and the local optimality test |
| `q2c.py`, `cstar.py` | refined-condition search and extraction check |
| `analyze.py`, `out/summary.txt` | table generation |
| `out/*.jsonl`, `out/*.log` | every search endpoint, including rays and chart coordinates |
| `bundle_inputs.txt` | archived inputs read (read-only) |

## Reproduction

Copy this folder and the inputs listed in `bundle_inputs.txt` with the same relative layout. Then run from the folder.

```sh
D="$PWD/try/qutrit-four-ray-bridge"
(cd /tmp && python3 -IS "$D/verify_bridge.py")        # exact; prints 3 EXACT lines, rejects 8/8 mutations
cd "$D"; pip install numpy scipy clarabel cvxpy
python3 stage1.py time
python3 stage1.py seeds .. out/seeds.jsonl
for k in 2.0 2.5 2.6 2.7 2.8 2.9 3.0 3.2 3.48 3.7320508; do python3 stage1.py q2 $k 24 2000 out/q2.jsonl; done
python3 stage1.py polish out/q2.jsonl 4 6000 out/q2_polish.jsonl
python3 stage1.py q3 9p 24 20000 out/q3.jsonl ..;  python3 stage1.py q3 7k 32 20000 out/q3.jsonl ..
TL=600 python3 stage1.py q1 7k 64 9000 out/q1.jsonl ..;  TL=600 python3 stage1.py q1 9p 24 9000 out/q1.jsonl ..
for k in 2.6666667 3.0 3.48; do SUB=5 python3 stage1.py q2 $k 16 1500 out/q2_5.jsonl; done
SUB=5 python3 stage1.py q3 9p 16 20000 out/q3_5.jsonl ..;  SUB=5 python3 stage1.py q3 7k 24 20000 out/q3_5.jsonl ..
python3 family.py; python3 famseed.py; python3 famlocal.py
for d in 0.375 0.3 0.2 0.1; do python3 q2c.py 3.7320509 $d 16 2000 out/q2c.jsonl; done
python3 q2c.py 3.7320509 0.375 32 5000 out/q2c_375.jsonl
python3 cstar.py
python3 build_certs.py out/family_h046.jsonl 2.7037 bridge_certificates.json   # float proposal for (H), (F)
python3 analyze.py out
```

The ES runs use fixed seeds but parallel completion order, so individual JSONL lines may come out in a different order.
The exact verifier is deterministic.
