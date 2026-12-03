# Five-ray frames with trace weights between 0.5995 and 0.6005

**Exact.** Every rank-one qutrit POVM with five traces in this closed interval is projectively simulable at visibility strictly greater than $15001/20000=0.75005$. The simulation works for every admissible cost, including at the band endpoints. All geometries and allowed phases are included. The band has an interior in the four independent weight coordinates. This is a sufficient region. Wider bands and the global N22 thresholds remain open.

## Why the unequal weights cancel

**Exact.** Write $E_j=c_jP_j$ with unit-trace rank-one $P_j$ and $\sum c_jP_j=I$. Set $t_{ij}=\operatorname{tr}(P_iP_j)$, $r_i=\sqrt{1-c_i}$, $g_i=1/r_i-1$ and $\lambda=1/\sum_i r_i(1+r_i)$. Delete label $i$ with probability $p_i=\lambda c_i/g_i=\lambda r_i(1+r_i)$. Normalize the remaining effects by congruence with $I+g_iP_i=(I-c_iP_i)^{-1/2}$. The surviving effect with label $j$ has trace $c_j[1+c_i t_{ij}/(1-c_i)]\ge c_j$. Thus the four-ray cover only needs a trace floor of $1199/2000$. It proves a common visibility $b=167/200$ using 475 closed boxes, 649 archived CUDA vertex records and seven additional CPU-generated records. The same rational corner checks and the same interpolation proof from the equal-weight report apply, with the new trace floor in both the domain test and the residual inequality.

Let $C$ denote the POVM obtained by averaging those normalized four-ray measurements with probabilities $p_i$. Its depolarization $D_b(C)$ is simulable. Since $\sum p_i g_iP_i=\lambda I$, expansion gives
$$
 C_j/c_j=[1+2\lambda-p_j(1+2g_j)]P_j+
     \sum_{i\ne j}p_i g_i^2 t_{ij}P_i .
$$
Add an unnormalized binary test on $P_i$ with mass $h_i=b p_i g_i^2(1-c_i)$. On success output $i$. On failure output $j\ne i$ with probability $c_j t_{ij}/(1-c_i)$. These probabilities sum to one by tightness. The negative projector terms from the failures cancel the mixed projector terms of $D_b(C)$ label by label. The remaining signal coefficient is exactly $b$ since $p_j(1+2g_j)-h_j/(bc_j)=2\lambda$. In terms of $r_j$ the latter identity is $r(1+r)+2(1-r^2)-r(1-r)=2$.

The resulting unnormalized effects equal $bE_j+c_j w_j I/3$, where
$$
 w_j=1-b+\lambda\left[(1+2b)\sum_{i\ne j}c_i g_i t_{ij}
                  -(1-b)(1-c_j)g_j\right].
$$
Choose any $w\ge\max_j w_j$ and add label-only outputs with masses $c_j(w-w_j)/3$. The full mixture now sums to $(b+w)I$. Normalizing gives exactly $D_{b/(b+w)}(E)$, since $\sum c_j=3$.

**Exact bound.** For $c_j\in[l,h]$, enclose $\sqrt{1-h}$ from below by $r_-$ and $\sqrt{1-l}$ from above by $r_+$. Write $g_+=1/r_--1$ and $g_-=1/r_+-1$. The sum of $c_i t_{ij}$ over $i\ne j$ is $1-c_j$. Consequently the following common upper bound on the white coefficients suffices.
$$
 w=1-b+\frac{(1-l)[(1+2b)g_+-(1-b)g_-]}{5r_-(1+r_-)} .
$$
The square-root enclosures are outward rational bounds, checked by squaring. For the certified trace band the verifier proves $b/(b+w)>15001/20000$.

**Next target, conditional.** For $l=0.595$, $h=0.605$ and $b=21/25$, the same rational inequality gives $b/(b+w)>0.7512$. The remaining task for this route is to certify every four-ray qutrit frame of minimum trace at least $0.595$ at visibility $0.84$. This calculation alone does not certify that larger band.

## Reproduction

The bundled GPU records originated in the equal-weight experiment. The seven new records were proposed locally by Clarabel. No GPU is required to replay the proof.

From the repository root, set the path and replay the self-contained archive. Four injected mutations remove a vertex, misweight the binary branch, invalidate a square-root enclosure, and overstate the final bound. Each must raise an assertion.

```sh
proof_dir="$PWD/try/qutrit-five-near-equal-band"
(cd /tmp && python3 -IS "$proof_dir/verify_band.pyz")
for m in omit binary root overclaim; do
    (cd /tmp && python3 -IS "$proof_dir/verify_band.pyz" "$m") && exit 1
done
```
