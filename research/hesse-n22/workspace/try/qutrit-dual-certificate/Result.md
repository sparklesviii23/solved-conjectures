# Two exact dual obstructions at 191/250

**Exact computer-assisted result.** At $V=191/250=0.764$ the homogeneous signed objective has optimum zero in each of the following fixed programs.

| Program | Signed columns | PSD blocks | Exact sum of ranks |
|---|---:|---:|---:|
| [p, pair harmonics](../qutrit-pair-harmonics/Result.md) | 2,766 | 5,465 | 49,501 |
| [f, fifth-draw couplings](../qutrit-fifth-draw/Result.md) | 2,967 | 5,251 | 50,637 |

Both functionals violate the same fourth-power centering equality. No probability mixture of physical frames has their measured values. Both are excluded on **both** sides of a design-defect split at $31/500$ by different nonnegative mark weights. These are restrictions on two particular polynomial programs. They give no upper bound on the universal visibility, and they do not prove that the two enlarged programs will work. No claim is made about optimality at a smaller visibility, about estimators using different residual inequalities, or about all linear-in-cost strategies.

## Replay

From this directory use Python with NumPy and SciPy and leave assertions enabled. Keep the sibling source directories on this branch. The first step builds about 400 MB of temporary integer matrices in the current directory. The supplied exact data are [p](p-exact.gz), [p kernels](p-kernels.gz), [f](f-exact.gz) and [f kernels](f-kernels.gz).

~~~sh
shasum -a 256 -c SHA256SUMS
PY=python3 sh run.sh
~~~

Compare [p verification](certp.log), [f verification](certf.log), [separating observables](ghost.log) and [negative controls](controls.log). The two numerical searches need not be run. Replaying only the final tests is possible after the matrix generation in [run.sh](run.sh).

## 1. Which programs are certified

Take the signed columns and the full, unreduced coefficient equalities of the two experiments linked above. Use the triple sizes $(12,10,6)$, fourth-layer degree 4, signed degree 2, unit level 2, principal minors and all default modes. Program p adds 270 pair-conditioned blocks. Program f instead adds degree-three fifth-draw blocks and links. The common triple layer includes 72 conditional harmonics. Use the exact parameter $\alpha=(1-V)/3=59/750$.

In unscaled lower-triangle coordinates write the coefficient equality as

$$
 \sum_{j=1}^m c_j z_j+\sum_b\sum_{a\ge h} B_{b,ah}X_{b,ah}=0,
 \qquad X_b\succeq 0,\qquad z_m=\delta .
$$

An off-diagonal column already accounts for both orders in the symmetric Gram expansion. There is no numerical row reduction in this definition. In [exactcone.py](exactcone.py) the search generators are evaluated with rational constants. This includes the thirds in the pair kernels and the independent draws. Each coefficient must be an integer or a Fraction. Free columns are cleared individually. For a block, let $d$ be a common positive denominator. Store rows $2d B_{b,aa}$ on the diagonal and $d B_{b,ah}$ off it. This is the matrix pencil scaled by $2d$. Program f has an extra triple coordinate at power $(4,0,0)$ used only in its signed constraints.

For each program [auditcone.py](auditcone.py) checks an integer vector $y$ and a positive integer $L$ with

$$
 \langle c_j,y\rangle=L\,1_{j=m},\qquad
 M_{b,aa}=2d\langle B_{b,aa},y\rangle,\qquad
 M_{b,ah}=d\langle B_{b,ah},y\rangle\quad(a>h),\qquad M_b\succeq0.
$$

Contracting gives $L\delta+\sum_b\operatorname{tr}(M_b X_b)/(2d_b)=0$, so $\delta\le0$. The zero solution is feasible. This works even if the discovery trace caps are removed.

For a proposed kernel the checker verifies the exact zero product and a nonsingular diagonal minor in its rows. Deleting the corresponding principal indices leaves a complement to the kernel. On that complement an integer congruence with strictly positive diagonal and strict diagonal dominance proves positive definiteness. The congruence is square. The positive definite result implies the transformation is injective. A floating eigenvector calculation only proposes the integer transformation. All dot products, kernel checks, ranks and strict dominance checks for acceptance use arbitrary precision integers. The tests reject wrong denominators, indefinite input, a false kernel, dependent kernel rows and an omitted kernel.

## 2. A missing physical identity

Write $\mathcal L$ for evaluation by $y/L$ on the coefficient arrays and use $\mathcal S(H)$ for the encoded sum of $H$ over ordered distinct triples $i,j,k$, with slot 0 the cost label $i$. Use the conventions of the [three-quarters proof](../qutrit-three-quarters/Result.md). Thus $\mathcal L\mathcal S(u_i s_i)/6=1$ by the signed target.

For every physical frame and any integer $r\ge0$ one has

$$
 Z_r=\frac{1}{6}\mathcal S\!\left(
 s_i u_i u_j x_{ij}^r (9-u_i-u_j-7u_k)\right)=0.
$$

Indeed $x_{ij}=\operatorname{tr}(P_i P_j)$ is independent of the completion $k$, and the other seven weights sum to $9-u_i-u_j$. This argument works with split labels and with zeros. It also works under any linear combination of evaluations on physical inputs.

Both supplied functionals give zero on $Z_0,\dots,Z_3$. At $r=4$ the exact values are

$$
 \mathcal L_p Z_4=\frac{2630106057218129}{7782220156096217088},\qquad
 \mathcal L_f Z_4=\frac{3410455117124507}{7782220156096217088}.
$$

In particular both exceed $3/10000$. This isolates a new signed column that rules out both recovered functionals. An arbitrary extension onto untested rows can produce meaningless values. To avoid this problem [span.py](span.py) takes only scalar entries of the common positive cost blocks and scalar harmonic blocks. It builds their exact linear span by integer elimination, using all 4,470 selected columns of rank 329. The [test](ghost.py) separately verifies membership for all four exponent terms at each $r\le4$. Hence even a different extension agreeing on these Gram columns must violate the same identity.

## 3. A defect split

For physical weights $p_i=u_i/9$, put $\nu=\sum_{j,k}p_jp_k x_{jk}^2-1/6$ and $H_r=\mathcal S(s_i u_i^r)$. Then

$$
 G_r=\mathcal S\left(s_i u_i^r
 \left[u_j u_k(x_{jk}^2-1)+\tfrac27 u_i u_j(x_{ij}^2-1)+\tfrac{81}{56}\tfrac56\right]\right)
 =\tfrac{81}{56}\nu H_r.
$$

The subtraction of one removes the diagonal $j=k$. The two cases where the mark coincides with one of the drawn labels supply the factor $2/7$. The constant uses 56 ordered completions. All six observables $H_r,G_r$ for $0\le r\le2$ belong to the common span just described.

At a single frame each ratio $(56/81)\mathcal L G_r/\mathcal L H_r$ must equal $\nu$ for nonzero denominators. For p these three ratios round to $0.058191,0.055073,0.058004$. For f they round to $0.057437,0.054804,0.057747$. Ratios alone need not agree on a mixture. The following two inequalities exclude these functionals on the corresponding bands even for mixtures inside each band. Write $a=31/500$ and $D_r=(56/81)G_r-a H_r$.

* On $\nu\le a$ one has $D_0-2D_1+D_2\le0$ by the mark weight $(1-u_i)^2$. Both evaluations are strictly positive.
* On $\nu\ge a$ one has $D_1\ge0$ by the mark weight $u_i$. Both evaluations are strictly negative.

[ghost.log](ghost.log) lists the exact fractions, and also the inferred collision probabilities. [probe.py](probe.py) reconstructs additional moment checks by summing over all coincidence partitions, with [results](trace.log). The fourth-power equality in Section 2 already excludes mixtures across the entire range of $\nu$.

## 4. Discovery and reconstruction

The [floating-point reruns](../qutrit-dual-autopsy/Result.md) recovered scaled multipliers including the eliminated equations. The script [faces.py](faces.py) estimates kernels. [facial.py](facial.py) rounds candidates and adds linear equations for annihilation, sharing common kernel bases between the two runs. [rr.py](rr.py) produces an integer echelon form. [project.py](project.py) projects and substitutes rational coordinates. The [p projection](projp.log) passed. The [first f projection](projf.log) had negative eigenvalues. [repair.py](repair.py) corrected the small eigenvalues by minimum-norm steps before a second rational substitution, with the [numerical diagnostic](fix.log). These tuning steps are unnecessary for verification.

After running the two matrix assembly commands in run.sh, retain the same environment and use the following optional commands in a scratch copy. The files named p and f here are the recovered multipliers, not original physical systems.

~~~sh
for t in p f; do
    python3 faces.py "$t"
    python3 facial.py "$t"
    python3 rr.py "$t"
    python3 project.py "$t"
done
cp p-candidate.gz p-exact.gz
python3 repair.py f
python3 probe.py
~~~

The supplied kernels are independently checked in full. Machine-dependent pivot choices or convergence in these optional searches do not affect the certificate.
