# Five-ray qutrit frames with trace weights from 0.59 to 0.61

**Exact.** Every rank-one qutrit POVM with five effects and every trace in the closed interval $[59/100,61/100]$ has projective-simulation visibility strictly above $37591/50000=0.75182$. This covers all geometries, phases, endpoints and admissible costs. The four-ray theorem used here certifies visibility $843/1000$ for every four-ray qutrit POVM with minimum trace at least $59/100$. Global three-quarters and the qutrit Hesse target remain open.

| Evidence | Result |
|---|---|
| Exact cover | 1,476 closed leaves and 1,938 distinct vertices |
| Exact leaf counts | 1,162 of side 1/128, 259 of side 1/64 and 55 of side 1/32 |
| Float proposals, exact acceptance | 1,520 records reused from the prior RTX run, 283 replaced and 135 added by local CPU Clarabel fits |
| Exact validation | Isolated Python in a temporary directory under /tmp, with five injected mutations rejected |
| Standalone archive SHA-256 | e35cf63800db0824f1acd98ca70b47bea23af29c0bc39a0109e377c395eb72e5 |

This extension required no new GPU allocation. The previous report gives the [continuum interpolation argument](../qutrit-five-band-595/Result.md), and the underlying [weighted five-to-four reduction](../qutrit-five-near-equal-band/Result.md) specifies the simulators.

## Exact improvement to the five-ray bound

Write $c_i$ for the five traces and $r_i=\sqrt{1-c_i}$. In the weighted reduction the coefficient $\lambda$ obeys
$$
\lambda^{-1}=\sum_i r_i(1+r_i)=2+\sum_i r_i,
$$
since $\sum_i c_i=3$. For $l=3/5-\epsilon$, $h=3/5+\epsilon$, the concave function $\sum_i\sqrt{1-c_i}$ has a minimum at a vertex of the trace box intersected with this sum constraint. At a vertex at most one trace can be strictly between the endpoints, since two interior traces can be perturbed in opposite directions. The sum constraint forces two traces equal to $l$, two equal to $h$, and one equal to $3/5$. Hence
$$
\lambda\le [2+2\sqrt{1-l}+2\sqrt{1-h}+\sqrt{2/5}]^{-1}.
$$
The checker uses outward rational square-root bounds in this expression and in the white-noise coefficient from the weighted reduction. For $\epsilon=1/100$ and certified four-ray visibility $b=843/1000$ the guaranteed visibility is at least
$$
\frac{9063069425977150770807060227474595783}{12054748281210419787912565790942581000}
>\frac{37591}{50000}>\frac34 .
$$
The corner thresholds are $0.844,0.85,0.86$ across the three parts of the chart. The checker recomputes the partition, validates every required vertex, and applies the interpolation inequalities throughout each leaf.

## Next target and a limit on the current method

**Conditional, exact.** A four-ray cover at $211/250=0.844$ for minimum trace $117/200=0.585$ would certify every five-ray frame in $[0.585,0.615]$ above $15001/20000=0.75005$. The scalar implication is included in the verifier. That four-ray cover remains to be constructed.

**Exact obstruction for a wider band.** A simple flagged trine limits any common four-ray visibility in the relevant domain to $11/13$. At the band $[0.58,0.62]$ a realizable five-ray frame makes the same fixed-visibility deletion and white-noise construction deliver less than $0.74914$, even granting it $11/13$. Thus this method needs stronger geometric information to reach that band. One next step is to retain the individual visibility bounds of the five deleted measurements and their actual overlaps.

### Four-ray ceiling

Let $F$ be the flag projector and $Q=I-F$. The other three effects are the qubit trine with traces $2/3$, Bloch vectors $n_j$ and Pauli matrices $\sigma$ on $Q$. Use the witness $A_0=0$ and $A_j=-3F/10-7Q/10+n_j\cdot\sigma$. Its score on the depolarized trine is $(26v-17)/15$.

A basis projector in slot $i$ has flag weight $1-t_i$ and plane part $(t_iQ+a_i\cdot\sigma)/2$, with $|a_i|\le t_i$, $\sum t_i=2$, and $\sum a_i=0$. Each deterministic labeling with no flag or at least two flags scores at most $3/10$, using respectively the sum of the plane traces or the largest eigenvalue of a single trine witness. For exactly one flag put $T=t_1+t_2\in[1,2]$ for the trine-labeled slots. Their constant contribution is $u(T)=-(3/10)(2-T)-(7/10)T$. If the two labels coincide their Bloch contribution is at most $2-T$.

For distinct labels, average with the operation exchanging the two slots and rotating about their Bloch bisector by $\pi$. The scores agree and the averaged slots each have plane trace $T/2$. Half their Bloch sum and difference, of lengths $s,d$, obey $s^2+d^2\le T^2/4$ and $s\le(2-T)/2$ by the third slot. The Bloch score is at most $s+\sqrt3\,d$. Its free maximum is $T$ at $s=T/4$. For $T\le4/3$, $u(T)+T\le1/5$. For $T\ge4/3$ the cap on $s$ gives a total score at most $u(T)+(2-T)/2+\sqrt{3(T-1)}\le1/3$. The last bound follows by completing the square. Convex mixtures and random relabeling preserve this upper bound. Comparing with the signal score yields $v\le11/13$.

### Realizing the five-ray obstruction

Take five traces $(l,h,h,l,3/5)$ with $l=0.58,h=0.62$. Construct their rank-two Parseval complement with weights $1-c_i$ and directions $e_1$, $(\sqrt u,\sqrt{1-u})$, $(\sqrt u,-\sqrt{1-u})$, $e_2$, $e_2$, where $u=l/[2(1-h)]$. Direct multiplication gives the plane identity, so its orthogonal complement gives a physical qutrit frame. For $j=1$ the only other directions with nonzero overlap are the two labels of trace $h$. Indeed the off-diagonal entries of the complementary Gram projections are negatives of one another. Tightness implies $\sum_{i\ne1}c_i t_{i1}=1-l$, with $t_{ij}=\operatorname{tr}(P_iP_j)$. Thus the bound $\sum_{i\ne1}c_i g_i t_{i1}\le(1-l)g(h)$ is attained, with $g(c)=1/\sqrt{1-c}-1$. The extremal formula for $\lambda$ is attained as well.

For this frame the construction using a common $b$ and label-only white-noise top-ups can achieve at most
$$
\frac{b}{1+\lambda(1-l)[(1+2b)g(h)-(1-b)g(l)]}.
$$
The expression is increasing in $b$, since its denominator has positive constant term and is affine in $b$. Substitution of the four-ray ceiling and outward rational bounds gives less than $0.74914$. This diagnoses the common-visibility proof method. The physical frame's optimal visibility can be higher.

## Replay

From the repository root, run either standalone check. For the main archive, the modes omit, slot, binary, root and overclaim must each fail. The method-limit checker rejects score and overlap. The optional regenerate.py recreates the main archive from the previous GPU records and local proposals using the repository's Clarabel environment.

```sh
proof_dir="$PWD/try/qutrit-five-band-590"
(cd /tmp && python3 -IS "$proof_dir/verify_band_590.pyz")
(cd /tmp && python3 -IS "$proof_dir/method_limit.py")
```
