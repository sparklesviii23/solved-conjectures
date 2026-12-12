# Five contacts suffice at visibility 397/500

**Exact computer-assisted theorem.** Let $P_i$ be at most five rank-one projections on $\mathbb C^3$ with nonnegative $u_i$ such that $\sum_i u_iP_i=3I$. For any positive semidefinite $A_i$ with $A_iP_i=0$, some orthonormal basis of projections $R_b$ and some assignment of labels $j_b$ satisfy

$$
 \sum_{b=1}^3 \operatorname{tr}(A_{j_b}R_b)
 \le \frac{103}{1500}\sum_{b=1}^3 \operatorname{tr} A_{j_b}.
$$

Repeated labels are allowed. The costs can have unequal traces and arbitrary directions on the complementary planes. Here $V=397/500$ and $\alpha=(1-V)/3$. This exceeds $v_H=(1+4\cos(\pi/9))/6$. For example, $t=3+6v_H$ satisfies $t(t-6)^2=24$, with $t>6$, and the strictly increasing left side exceeds 24 at $3+6V$.

**Corollaries.** Every qutrit POVM with at most four outcomes admits projective simulation at visibility $397/500$. Also, every strict separating tuple for the unrestricted problem at $v_H$ must require at least six positive contacts in its identity resolution. The result includes the contact geometry of the flagged qubit tetrahedron. The unrestricted Hesse theorem remains open.

For the first corollary, use the [separation argument](../qutrit-three-quarters/Result.md#1-reduction-to-nine-slots) and choose an extreme maximizing input POVM. Such a choice exists because the maximizers form a nonempty compact face. Two positive effects of rank at least two would have a common ray in their ranges. Adding and subtracting a sufficiently small multiple of its projection on the two effects gives a two-sided perturbation, contrary to extremality. A rank-three effect can coexist only with zero effects by the same argument. Thus either there is a single nonzero effect $I$, or at most one rank-two effect and all other positive effects are rank one. The total rank is at most five. Splitting spectrally and attaching the parent costs gives precisely the contacts of the theorem, which contradicts strict separation. For the second corollary the loss decreases as visibility decreases, so the same basis suffices. Five **outcome labels** can require six spectral slots. No general five-outcome assertion is used.

## Exact replay

Use Python 3.10 or later with assertions active. Only [replay.py](replay.py) and [v5.gz](v5.gz) are needed to check the certificate.

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/replay.py" "$D/v5.gz" 397/500 5
~~~

Or use the full test suite from this directory. It also checks rejection of a mismatched slot count.

~~~sh
sh check.sh 5 397/500
shasum -a 256 -c SHA256SUMS
~~~

The [integer run](exact5.log) gives

$$
 18\delta=\frac{463529926326447}{17592186044416},\qquad
 D_3=\frac{500569553258965921723}{586180435092963328000},\qquad
 D_4=\frac{1507526598294448893}{2845536092684288000},
$$
$$
 18\delta-D_3-D_4=\frac{14633928877652754869819}{586180435092963328000}>0.
$$

These units depend on the certificate normalization. The [audit](audit5.log) verifies 5,195 positive definite blocks. Dropping either the conditional pair kernels or the angular blocks with all other coefficients held fixed gives a negative bound. Supplementary tests check the [582 balance transfers](contraction5.log) on two rational five-slot frames, [angular expansions](angles5.log) including the diagonal, and [mass bounds](masses5.log) on 795 sorted weight vectors at denominator six with all 32 trace corners and 22 marked exponent patterns. The proof covers continuous inputs.

## Counting proof

Assume strict loss on every labelled basis. Pad to $n=5$ slots with copies of one existing contact at zero weight if needed. Let $s_i=\operatorname{tr}A_i$, $M=\sum u_i s_i/9$, $R=1/\alpha-2$. Then $\sum u_i=9$, $u_i\le3$, $M>0$ and $0<s_i\le R s_j$ as in the [basic reduction](../qutrit-three-quarters/Result.md#1-reduction-to-nine-slots). In particular $s_i\le RM$.

Use the local tests and corrected losses from [the three-quarters proof](../qutrit-three-quarters/Result.md), [pooled ternary effects](../qutrit-aggregate-bases/Result.md), [conditional harmonics](../qutrit-conditional-harmonics/Result.md) and [distinct weight estimates](../qutrit-residual-compression/Result.md). Here are all changes needed to those arguments for $n$ slots, $4\le n\le9$.

1. For fixed first and second labels and a third distinct label, the centered terms are
   $L=w(Z-I/3)+[u(X-I/3)+v(Y-I/3)]/(n-2)$ and $d=w-(9-u-v)/(n-2)$. They sum to zero over the $n-2$ completions. In the single-label row identities replace the denominator 8 by $n-1$, since the frame sums after removing the first slot are $9-u$ and $3I-uX$. The signed target $\delta us/6$ over ordered distinct triples now totals $\frac32(n-1)(n-2)\delta M$.
2. In the conditional harmonic blocks the diagonal term for a fixed pair is repeated $n-2$ times. Its restoring coefficient is $1/(n-2)$. The pair kernels and the signed quartet contractions use exact sums over unused slots. They depend on $9-\sum u_i$ and $3I-\sum u_iP_i$ over retained labels, which are unchanged. The local Gram inequalities, balance correction, symmetry factors and common shifts use only the dimension and the local slots.
3. The trace estimate becomes $3\sum s_i=9M+\sum(3-u_i)s_i\le[9+(3n-9)R]M$. With $h$ the marked exponent and $a\ge b$ the remaining exponents use the following upper bounds $A-Bu_i$ for the sum of $u_j^a u_k^b$ over ordered distinct $j,k$ different from $i$.

| Case | $A-Bu_i$ |
|---|---|
| $a=b=0$ | $(n-1)(n-2)$ |
| $a\ge1,b=0$ | $(n-2)3^{a-1}(9-u_i)$ |
| $a=b=1$ | $(n-2)(81-15u_i)/(n-1)$ |
| $a\ge2,b\ge1$ | $18\cdot3^{a+b-3}(9-u_i)$ |

The first two rows count completions and use $u^a\le3^{a-1}u$. The third deletes the diagonal and uses Cauchy–Schwarz on the $n-1$ remaining weights with $(9-u_i)^2\le81-15u_i$. The last uses $u_j(9-u_j)\le18$. After multiplying by $s_i u_i^h$ and summing, divide by $M$. The bound for $h=0$ is $[3+(n-3)R]A-9B$. For $h\ge1$ it is $9\cdot3^{h-1}A$. Use these factors in the [triple charge](../qutrit-residual-compression/Result.md#3-closing-the-bound).

4. At fixed first slot, averaging the other $n-1$ weights with total at most 9 gives an upper bound $(n-1)(n-2)(n-3)(9/(n-1))^3$ on the ordered sum of three distinct weight products. Pair averaging increases or preserves the elementary symmetric polynomial of degree three. Hence
$$
 D_4=9(n-1)(n-2)(n-3)\left(\frac9{n-1}\right)^3(e_0+4e_1+4e_2/9).
$$

The resulting inequality $\frac32(n-1)(n-2)\delta M\le(D_3+D_4)M$ contradicts the exact margin for $n=5$. This proves the theorem.

## Floating-point discovery

Use the environment and numerical dependencies from [the harmonic search](../qutrit-conditional-harmonics/Result.md#floating-point-discovery) in a scratch copy. The local moment generator and harmonic file read CONTACTS. The [small search](d5.log) with an extra residual determinant identity gave no positive candidate. The [larger search](a5.log) without this identity produced the [packed candidate](pack5.log).

~~~sh
CONTACTS=5 FOUR=3 DETFREE=1 SAVE=d5 IT=60 TOL=2e-7 python defect.py .794 8 6 4
CONTACTS=5 SAVE=a5 IT=64 TOL=2e-7 python spherical.py .794
CONTACTS=5 python pack.py a5.npz k5.gz 4 0 .794 .4 12 10 6
python3 -IS export.py k5.gz v5.gz
~~~

Only the explicit integer data and the exact inequalities enter the theorem.
