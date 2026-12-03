# Six-ray complement benchmark

**exact** — A nine-ray rational Parseval frame defeats every nonzero nonnegative weighting nonincreasing in the removed triple's determinant. Its weighted characteristic polynomial has a real root strictly above 0.600. This disproves the proposed universal root bound for that family. The best actual triple on the same frame has largest eigenvalue 1/3.

For a removed triple $T$, use $S_T=\sum_{i\in T}c_iP_i$ and average $p_T(x)=\det(xI-S_T)$ with normalized weights. The six retained rays have sum $I-S_T$. **exact** — A leaf with largest eigenvalue at most $3/5$ gives condition number at most $5/2$, since the retained matrix lies between $(2/5)I$ and $I$.

## Roots on the test frames

All entries in this table are **float**. The affine column uses $1-M/\max M$, and the prefix column takes the smallest largest root among all distinct threshold weights $1_{M\le b}$. Here $D_T=|\det[\psi_i,\psi_j,\psi_k]|^2$ and $e_3=\det S_T=c_ic_jc_kD_T$. Both orderings were evaluated on the unequal-weight adversaries. The uniform root was 0.63673537 throughout.

| Frame | Affine by D | Prefix by D | Affine by e₃ | Prefix by e₃ | Best actual leaf |
|---|---:|---:|---:|---:|---:|
| Hesse | 0.500000 | 0.500000 | 0.500000 | 0.500000 | 0.500000 |
| Archived max-min eigenvalue adversary | 0.634024 | 0.602753 | 0.624336 | 0.604298 | 0.592473 |
| Archived inherited-condition adversary | 0.618292 | 0.581596 | 0.613297 | 0.581596 | 0.574190 |
| Rational three-basis witness | 0.698581 | 0.636735 | 0.698581 | 0.636735 | 0.333333 |

## Why the weights fail

**exact** — Take three rational rotations about $(1,1,1)$ with unit quaternions $(1-3z^2,2z,2z,2z)/(1+3z^2)$, for $z=0,1/300,2/300$. Give every basis ray weight $1/3$. The verifier checks Parseval and distinctness. Sort all 84 triples by increasing determinant. At $x=3/5$ the largest prefix average of $p_T(x)$ is $-31/5250$. For decreasing weights $w_1\ge\cdots\ge w_{84}\ge w_{85}=0$, summation by parts makes the weighted mean a mixture of the prefix means with masses proportional to $j(w_j-w_{j+1})$. Thus the weighted monic cubic is negative at $3/5$ and eventually positive. The obstruction also applies to every admissible affine anti-volume weight on this frame. For the uniform cubic, $p(3/5)=-31/5250$ and $p'(3/5)=13/100$, so $1-\gamma\partial_x$ also fails for every $γ\ge0$.

**exact** — On Hesse the affine weight retains exactly the 12 zero-determinant triples. Their shared polynomial is $x(x-1/2)^2$. The support fails basis exchange. The first and second coordinate-pattern lines are disjoint supported triples, and replacing the first member of the first line by any member of the second gives an unsupported triple. The verifier checks the determinants in the Eisenstein integers. Hence even this successful Hesse weighting fails the support condition for a homogeneous multiaffine Lorentzian generating polynomial. [Brändén and Huh, definition and support characterization](https://annals.math.princeton.edu/2020/192-3/p04)

## Complex Hermitian polarization

**exact** — For a complex Hermitian rank-one family $A_i\succeq0$, the pencil $xI+\sum z_i A_i$ has strictly positive definite imaginary part when all imaginary parts are positive. A null vector would contradict this by taking its quadratic form. Its determinant has real coefficients by restriction to real arguments, and the rank-one determinant lemma makes it affine in each $z_i$. Polarizing the scalar $x$ uses the ordinary symmetric multiaffine polarization of this real-stable polynomial. Complex entries in the rays introduce no extra hypothesis. [Marcus, Spielman and Srivastava, determinant stability](https://arxiv.org/abs/1306.3969) · [Borcea, Brändén and Liggett, polarization and stability](https://arxiv.org/abs/0707.2340)

**exact** — Uniform descendants retain the MSS recursion. For $p=\det(xI-S_T)$ and $t=|T|$, summing the rank-one update over $j\notin T$ and using $\sum_{j\notin T} A_j=I-S_T$ gives
$$
\sum_{j\notin T}p_{T+j}=$6-t$p+$x-1$p'.
$$
For invertible $xI-S_T$ this follows by taking the trace against its inverse, and polynomial identity extends the formula to all $x$. Sibling rank-one Hermitian updates share an interlacer by eigenvalue interlacing. The uniform descendant operator multiplies by a power of $x-1$, differentiates, and divides out the common power. Each step preserves reality of the roots of the sibling mixtures. The verifier independently checks the recursion on a Gaussian-rational complex frame at every one of the 46 internal nodes and four abscissae per cubic. Determinant-dependent weights change this recursion. [Marcus, Spielman and Srivastava, Lemma 5.3 and Theorem 5.4](https://arxiv.org/pdf/1712.07766)

**Recommendation from the exact obstruction** — Retire monotone anti-volume weighting as a universal certificate for 2.50. A rule using another spectral coefficient, such as $e_2$, would require a new conditional interlacing argument. The six-ray subset-existence question remains open.


## Reproduction

From the checkout root, the first command verifies the **exact** statements' arithmetic and rejects five mutations, including a corrupted imaginary cycle product and an incorrect Hesse support. The second reproduces the **float** table.

```sh
root="$PWD"
(cd /tmp && python3 -IS "$root/try/qutrit-lorentzian-k6/verify.py")
PYTHONDONTWRITEBYTECODE=1 try/qutrit-lock-atlas/.venv/bin/python try/qutrit-lorentzian-k6/scan.py
```
