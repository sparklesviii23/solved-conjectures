# Testing the five deletions together in the 0.58–0.62 weight band

**Exact status.** The previous standalone certificate replays for every five-ray qutrit POVM with traces in the closed interval $[0.585,0.615]$ and gives visibility above $0.75005$. The full $[0.58,0.62]$ band remains open. The checks here use local CPU calculations and the projective-simulation definition of visibility. [Uniform five-ray result](../qutrit-five-band-585/Result.md)

## Two boundary geometries

| Evidence | Frame or region | Guaranteed or observed visibility |
|---|---|---|
| Exact, five deletions combined | The explicit frame which limits the earlier common-visibility construction | Greater than $0.757$ |
| Exact, five deletions combined on a closed cell | All physical frames within $10^{-6}$ of each of the five reference traces and ten reference squared complementary overlaps of the obstruction | Greater than $15079/20000=0.75395$ |
| Exact, direct five-label simulator | The same frame | At least $173/200=0.865$ |
| Exact, direct simulator with a perturbation bound | All physical POVMs with each effect within $c_j/80$ in operator norm of the corresponding reference effect | At least $3/4$ |
| Exact, five deletions combined | Two pairs of coincident complementary rays, with five traces $(0.58,0.60,0.58,0.62,0.62)$ | Greater than $1887/2500=0.7548$ |
| Float, finite scout | 96 physical frames, five four-ray SDPs each | Minimum $0.7555658842$. All 96 exceeded $3/4$. |

The first frame has weights $(0.58,0.62,0.62,0.58,0.60)$ and the complementary qubit frame given in the earlier method-limit proof. Using a single four-ray bound for every deletion gives less than $0.74914$ on this frame even at the maximum common level allowed by the flagged-trine witness. Its five individually certified deletions reach $0.892,0.863,0.863,0.849,0.849$. The five deletion certificates remain valid after undoing the permutations and unitaries used to check their four-ray representatives. [Definition of the obstruction and proof of the common-bound limit](../qutrit-five-band-590/Result.md)

For the small joint cell, squared complementary overlaps are measured between the normalized complementary qubit rays. The interval checker sorts the four trace lower endpoints and upper endpoints separately, encloses the corresponding Householder representatives, and checks all five deletion certificates and the combined white coefficient over the same box.

The direct radius is in a common operator basis with matched labels. With reference effects $E_j$, nearby effects $F_j$, $v=3/4$, $b=173/200$ and $\lambda=v/b$, the inverse-depolarized residual $D_3(D_v(F_j)-\lambda D_b(E_j))$ has minimum eigenvalue at least $c_j[(1-\lambda)/3-(6v-1)/80]>0$. The residual sums to $(1-\lambda)I$, so the universal one-third simulator supplies it. The direct bound uses nine certified ternary blocks at the reference frame.

For the second frame the complementary qubit Bloch directions form three groups, with labels $\{0,1\},\{2\},\{3,4\}$. Within each pair the directions coincide. The three group sums close a triangle. This specifies their pairwise overlaps exactly by the law of cosines. The individually certified deletion visibilities are $0.846,0.846,0.881,0.851,0.851$.

## Exact criterion for the next cover

Write the original effects as $E_j=c_jP_j$, put $t_{ij}=\operatorname{tr}(P_iP_j)$, $g_i=1/\sqrt{1-c_i}-1$ and $p_i=(c_i/g_i)/\sum_k(c_k/g_k)$. Let $B^{(i)}$ be the four-ray POVM obtained by deleting $i$ and normalizing the survivors. Its trace at $j\ne i$ is $d_{ij}=c_j(1+c_i t_{ij}/(1-c_i))$. Let $b_i>0$ be a certified visibility for that particular deletion.

Give the simulated $D_{b_i}(B^{(i)})$ unnormalized mass $p_i/b_i$. Its signal contribution is $p_i B^{(i)}$, independent of $b_i$. Add the binary test of $P_i$ with mass $p_i g_i^2(1-c_i)$, assigning its failure to $j\ne i$ with probability $c_jt_{ij}/(1-c_i)$. The cancellation used in the weighted reduction still holds and the combined signal is $E_j$. Its residual white component is $c_jW_jI/3$ where
$$
W_j=\sum_{i\ne j}p_i\left[(1/b_i-1)d_{ij}/c_j+3g_i^2t_{ij}\right].
$$
Top up labels to $W=\max_j W_j$ with nonnegative label-only outputs. Normalizing gives an exact visibility of $1/(1+W)$. Thus $W<1/3$ suffices for a strict three-quarters guarantee. [Weighted cancellation derivation](../qutrit-five-near-equal-band/Result.md)

The geometry can be organized into one table for all five deletions. If $z_i$ are the columns of the rank-two Parseval complement, set $a_i=1-c_i$ and $x_{ij}=a_i a_j-|z_i^*z_j|^2$. The table is symmetric with zero diagonal and each row sums to $a_i$ by Parseval. For $i\ne j$, the complementary Gram projections give $c_i c_jt_{ij}=a_i a_j-x_{ij}$ and $d_{ij}=1-x_{ij}/a_i$. Each four-ray frame is determined up to unitary, label permutation and column phases by its four traces. A cover can therefore look up all five $b_i$ using this shared table and bound the five $W_j$ on the same cell.

## Float scout and next calculation

The scout used seed 585620, with 32 equal-weight frames, 32 weight-box vertices in varied label orders and 32 interior weight vectors. Shape choices included interior points, near-degenerate triangles, and real and complex folds. Each of the 480 four-ray full SDPs supplied a floating-point estimate for its own deletion. The least margin occurred near the two-pair boundary, at diagonal coordinates approximately $(0.81992,0.759964)$. Sampling gives no band-wide certificate. [Scout records](scout.json)

**Next proof target.** Cover the entire two-pair boundary family as the five weights vary over $[0.58,0.62]$ with sum three. It has explicit overlaps from the group-weight triangle and contains the limit of the lowest-scoring sample. Grow certified cells from that boundary into nearby shapes, then cover the remaining interior. On boxes where the joint upper bound for $W$ reaches $1/3$, subdivide or try the direct five-label simulator. Report any uncovered boxes explicitly.

## Reproduction

The zip applications contain their own source and integer certificate data. They were replayed with standard-library Python in a new directory under /tmp. The point checkers rejected their five applicable injected errors. The joint-cell checker rejected four mutations, including a false enlargement of the cell. The float scout uses the repository's Clarabel environment and runs from the repository root.

```sh
proof_dir="$PWD/try/qutrit-five-joint-deletions-580"
for v in verify_obstruction_joint verify_obstruction_direct verify_two_pair verify_joint_cell; do
  (cd /tmp && python3 -IS "$proof_dir/$v.pyz") || exit 1
done
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 try/qutrit-lock-atlas/.venv/bin/python "$proof_dir/scout.py"
```
