# Two-invariant four-ray rule $\kappa^*(F)\le K(\min D_T)$: hard stop

**Verdict.** The hard stop rule fired. **Exact:** every quartet of the Hesse SIC, and of each admissible Hesse
seven-subset, is dominated by an explicit four-ray set $F_0$ whose four-label lock fails at $v=3/4$. Here "dominated"
means $\min D_T(F_0)\ge3/8\ge\min D_T(F)$ and $\kappa^*(F_0)\le3.701<3.73205\le\kappa^*(F)$. Therefore no monotone rule
"lock every quartet with $\kappa^*\le K(\min D_T)$" can extract a locking quartet from Hesse. **Four-ray
$(\kappa^*,\min D_T)$ extraction is closed.** The float scan also finds 30 further dominated geometries among the 348.

Labels: **exact** means `verify_curve.py` (standard library only, `python3 -IS` from `/tmp`, 10 of 10 injected
mutations rejected). **float** means Clarabel solves and (1+1)-evolution-strategy searches. All computation ran in the
Quadrillion workspace, on its CPU environment and on the CPU cores of an L4 machine. No existing folder in `try/` was
modified. The code reuses `../qutrit-four-ray-bridge/` read-only.

## Exact certificate (`verify_curve.py`, `curve_certificates.json`)

| Claim | Statement |
|---|---|
| (H) | All 126 Hesse quartets have $\kappa^*(F)\ge74641/20000=3.73205$, by dual PSD certificates in $\mathbb Q(\omega)$. |
| (DH) | All 126 Hesse quartets have $\min_TD_T(F)\le3/8$, where $D_T=\lvert\det[q_i,q_j,q_k]\rvert^2/\prod\lvert q\rvert^2$. The verifier computes every $D_T$ exactly; the maximum over quartets equals $3/8$. |
| (A) | All 36 Hesse seven-subsets are admissible: equal weights give $\tfrac32I\preceq S\preceq3I$. Their quartets are Hesse quartets. |
| (F) | $F_0$, with exact rays in $\mathbb Q(\omega)$, has $\kappa^*(F_0)\le3701/1000$ via an exact witness. It carries exact separating costs for all 20 label multisets. Its four-label lock **fails** at $v=3/4$, with normalised gap $2.737\times10^{-3}$. |
| (DF) | Every triple determinant of $F_0$ satisfies $D_T\ge3/8$ exactly. |

The 10 mutations are:
- raise the Hesse claim to 3.8;
- drop a Hesse subset;
- swap a Hesse dual;
- lower the conditioning bound;
- drop a label multiset;
- raise η;
- bump H;
- lower the κ claim;
- raise the $F_0$ min D claim to 1/2;
- raise the $F_0$ κ claim above the Hesse bound.

All are rejected. [Log](out/verification.log). SHA-256: `verify_curve.py` `d3207cf6…270e`, `curve_certificates.json` `0e728ab2…6b98`.

**Why this closes the rule.** Let $\mathcal C=\{(\delta,\kappa):\kappa\le K(\delta)\}$ with $K$ nondecreasing. Suppose
$\mathcal C$ contains some Hesse quartet $(\delta_F,\kappa_F)$. Since $\delta_{F_0}\ge\delta_F$ and
$\kappa_{F_0}<\kappa_F$, it also contains $F_0$, which does not lock. So $K(3/8)\ge3.73205$, the value Hesse needs, is
impossible. This **corrects** the bridge entry "δ=3/8: no failure found, +0.000264". That search was a weak ES. Searching
directly for the smallest $\kappa^*$ among failing sets finds them.

## Float: the failure staircase $\hat K(\delta)$

`curve.py` minimises $\kappa^*(F)+200\max(0,\mathrm{eps4}+10^{-5})+200\max(0,\delta-\min D_T)$ over free rays. It uses
12 starts per $\delta$ of 1200 solves each, seeded from the bridge's failing endpoints, and records every failing set it
evaluates. $\hat K(\delta)=\min\{\kappa^*(F):F$ fails, $\min D_T(F)\ge\delta\}$ is an **upper** estimate of $K(\delta)$.

| $\delta$ | 0 | 0.05 | 0.10 | 0.15 | 0.20 | 0.25 | 0.30 | 0.35 | 0.375 |
|---|---|---|---|---|---|---|---|---|---|
| $\hat K(\delta)$ | 2.58202 | 2.73894 | 2.86615 | 2.99754 | 3.08099 | 3.15011 | 3.26291 | 3.40195 | **3.44550** |

At $\delta=0$ the bridge family $R(h)$ gives the sharper value $2.5791$. The staircase is close to linear in this range,
roughly $K\approx2.58+2.3\,\delta$, but it is only an upper estimate, so **no analytic formula is claimed**. Polishing a
failing set under $\min D_T\ge0.38$ and $\kappa^*\le3.70$ deepened the failure to eps4 $=-0.002737$. That polished set is
$F_0$. [Search log](out/curve.log)

## Float: extraction across the 348 saved admissible geometries

For each geometry, `extract.py` tests every quartet against the failing sets found. A quartet is dominated when some
failing set has larger $\min D_T$ and smaller $\kappa^*$. A geometry is obstructed when all its quartets are dominated.

| Result | Value |
|---|---|
| Obstructed geometries | **31 / 348** |
| Which | Hesse (9 rays); Two-Trine $x=0.2$ with $e_0$; box; 3 Hesse-seed self-lock survivors; 13 two-axis finalists; 13 Q1 search endpoints |
| Worst margin $\hat K(\min D_T)-\kappa^*$ of the best quartet | $-0.2866$ (Hesse) |
| Non-obstructed geometries | 317, smallest positive margin $+0.0538$ |
| triple-obstruction | not obstructed: best quartet $\min D_T=0.3346$, $\kappa^*=3.018$, margin $+0.376$ |
| boundary-0 | not obstructed: $\min D_T=0.426$, $\kappa^*=2.347$, no failing set found above that $\delta$ |
| box | obstructed, margin $-0.079$ |
| Two-Trine $x=0.2$ with $e_0$ | obstructed, margin $-0.227$ |

Only the Hesse case is certified exactly. The other 30 are float.

## Reproduction

```sh
D="$PWD/try/qutrit-four-ray-curve"
(cd /tmp && python3 -IS "$D/verify_curve.py")      # exact; 10 mutations
cd "$D"
python3 curve.py 12 1200 out/curve.jsonl            # float staircase (needs ../qutrit-four-ray-bridge)
python3 extract.py out/curve.jsonl out/extract.json # float extraction test
python3 polish_fail.py                              # float polish of F0
python3 build_curve.py                              # float proposer of curve_certificates.json
```
