# Biquadratic balancing and a common three-frame assignment

**Exact construction.** Every complex $3\times3$ matrix gives three positive semidefinite effects of equal trace whose sum is a scalar matrix, by a polynomial of bidegree $(2,2)$. The map is exact on scalar multiples of unitaries. Two coefficients in its positive correction are optimal within the stated ansatz. This avoids solving separate trace and completeness equations in the interpolation below.

A single polynomial rule produces a valid scaled ternary strategy on every triple. Its average gives the contact inequality at
$v_H=(1+4\cos(\pi/9))/6$ for each of the following inputs, with arbitrary positive costs on the complementary planes.

| Input | Guaranteed contact visibility |
| --- | ---: |
| Hesse | $v_H$ |
| Flagged qubit tetrahedron | $1-3q_f>0.798452$ |
| Six-ray Two-Trine with common squared component $1/3$ | $2059/2500=0.8236$ |
| [Rotated six-ray example](../qutrit-six-offplane/Result.md) | $v_H+3/1000$ |

For the first two inputs the actual depolarized effects are obtained at the tabulated visibilities. For the other two the assertion is the compressed cost inequality. It does not assert that this particular average equals the full depolarized measurement.

**Limitation.** The rule is globally balanced, but its fixed weights give excessive cost on many other frames. It does not prove the conjecture. The exact negative result for the first interpolation attempt and the larger numerical stress tests are reported below.

## 1. Polynomial balance

Let $Y=[y_0,y_1,y_2]$ be arbitrary, $B=YY^*$, $L=Y^*Y$, $a=\operatorname{tr}(B)/3$, $H=B-aI$, $G=L-aI$, and $\tau=\operatorname{tr}H^2=\operatorname{tr}G^2$. For any vector write $P(y)=yy^*$, including when $y$ is unnormalized. Let $z_i$ be column $i$ of $\operatorname{adj}(Y)^*$. Set
$$
 K_i=\frac{8\tau I-7H^2-7(G^2)_{ii}I+2G_{ii}H}{21},\qquad
 T_i=aP(y_i)+P(z_i)+K_i.
$$
Then for $s=2a^2+13\tau/42$,
$$
 K_i\succeq 0,\qquad T_i\succeq 0,\qquad
 \sum_i T_i=sI,\qquad \operatorname{tr}T_i=s.
$$
Only $Y=0$ has $s=0$. If $Y$ is unitary then $T_i=2P(y_i)$. A common scalar rescaling of $Y$ multiplies the tuple by the fourth power of its modulus.

To prove positivity, $H$ and $G$ have the same eigenvalues. On a left eigenvector with eigenvalue $u$, the eigenvalue of $21K_i$ is a convex combination over the right spectrum of
$$
 8\tau-7u^2-7v^2+2uv .
$$
The weights are squared overlaps of the coordinate vector $e_i$ with the corresponding right eigenvectors. If the two eigenvalue indices are equal and the other eigenvalues are $b,c$, this is $4(b-c)^2$. If the indices differ, the remaining eigenvalue is $-u-v$ and the expression is $9(u+v)^2$.

For balance, $\sum_iP(z_i)=\operatorname{adj}B$ and $\|z_i\|^2=(\operatorname{adj}L)_{ii}$ by the adjugate identities, including singular matrices by continuity. The identity
$$
 aB+\operatorname{adj}B=(2a^2-\tau/2)I+H^2
$$
and its counterpart for $L$ give the claimed sum and traces since $\sum_i K_i=(17\tau/21)I-H^2$ and $\operatorname{tr}K_i=17\tau/21-(G^2)_{ii}$. Hence the tuple is a scaled mixture of orthonormal-basis measurements by the [three-effect convexity argument](../qutrit-basis-completion/Result.md).

For the coefficient claim replace $K_i$ by
$$
 (c\tau I-H^2-(G^2)_{ii}I+bG_{ii}H)/3 .
$$
Requiring this correction itself to be positive for every matrix forces $c\ge(4-2b)/3$ by using equal indices in spectrum $(2,-1,-1)$ at eigenvalue 2. Distinct indices at $1,-1$ in $(1,-1,0)$ force $c\ge1+b/2$. These spectra and coordinate eigenvectors are realized by diagonal matrices after adding a sufficiently large scalar to the spectrum of $H$ and taking square roots. The smallest possible $c$ is $8/7$, achieved at $b=2/7$. This minimizes the common trace at each fixed $a,\tau$ within this ansatz.

For use with phases, $T_i$ is affine in $P(y_i)$ for fixed $B$. Indeed
$P(z_i)=\operatorname{adj}(B-P(y_i))$, and the adjugate is quadratic with $\operatorname{adj}(P(y_i))=0$. Also $G_{ii}=\|y_i\|^2-a$ and $(G^2)_{ii}=y_i^*(B-2aI)y_i+a^2$. This gives the assertion.

## 2. One polynomial rule on all triples

Write $\mathcal B(Y)=(T_i/2)_i$. For a triple of unit columns $V$ put $B_0=VV^*$, $P_i=P(v_i)$, $x_{ij}=\operatorname{tr}(P_iP_j)$, $D=\det B_0$, $S=\sum_{i<j} x_{ij}$ and
$$
 h=8(S+D-1),\qquad f=(5S+14D-9)/2,\qquad t=(27-21S-30D)/2.
$$
These are barycentric coordinates for the three reference points
$(3/4,3/8),(1/3,2/3),(5/9,4/9)$ in the $(S,D)$ plane. Use the sum of the following tuples. The terms called bases below are fed to $\mathcal B$ even when the input columns away from the reference are not orthonormal.

1. **Polar term.** Take $Dh^2\mathcal B(Y)$ with the [preconditioned polar matrix](../qutrit-algebraic-bases/Result.md)
$$
 Y=\frac{(3+q_*)I-B_0+(p_*/r_*)\operatorname{adj}B_0}{p_*q_*-r_*}\ V,\qquad
 p_*=\sqrt{4+4\cos(\pi/9)},\quad q_*=(p_*^2-3)/2,\quad r_*=\sqrt{3/8}.
$$
2. **Tilted term.** For each pair $i,j$ and remaining index $k$, put $x=1/\sqrt3$. Take the smaller root $q_f$ of
$$
 (3+x)^2 q_f^2+(4/3-2(3+x))q_f+1/3=0.
$$
For the order $i,j$ define $e_\pm=(v_i\pm P_jv_i/x)/\sqrt{2(1\pm x)}$. For each sign $\sigma=\pm1$ use the columns
$$
 u_{i,j}=e_+/\sqrt2\ \pm\big(\sqrt{1/2-q_f}\,e_-+\sigma\sqrt{q_f}\,v_k\big),\qquad
 u_k=\sqrt{2q_f}\,e_- -\sigma\sqrt{1-2q_f}\,v_k.
$$
The positive choice in $u_{i,j}$ is for the first index. Average $\mathcal B(U)$ over the two signs and the two orders of the pair, retaining the assigned labels, and multiply by $3Df^2 x_{ij}$. Reversing the orientation in [three.py](three.py) negates $e_-$ and exchanges the two signs, which gives the same average. In each orientation $UU^*=P(e_+)+P(e_-)+P(v_k)$ by a real orthogonal change of columns. Affinity from Section 1 shows that averaging over signs removes the relative phase of $v_k$.
3. **Two-Trine term.** For each pair with third ray $v_k$ let $z=x_{ij}$ and
$$
 L=P_i+P_j-P_iP_j-P_jP_i,\quad N=(1-z)I-L,\quad
 l=\frac{3\sqrt3}{2}Lv_k,\quad m=\frac3{\sqrt2}(P_i-P_j)v_k,\quad
 d=\frac32\sqrt{3/2}\,Nv_k .
$$
With $b=21/50$, $c=\sqrt{1-b^2}$ use the three columns
$$
 u_{i,j}=(cl-bd\pm m)/\sqrt2,\qquad u_k=bl+cd .
$$
Add $Dt^2((9z-1)/2)^2\mathcal B(U)$.

Every weight is nonnegative. Every term has equal traces and scalar sum by Section 1. Rephasing columns leaves all effects unchanged. The rule is permutation equivariant and unitary covariant. All dependent triples give zero. Each independent triple has positive mass. If $h\ne0$, the polar multiplier is positive definite. If $h=0$ and $f\ne0$, a positive pair overlap suffices for the tilted term. At $S=0,D=1$, the last term is nonzero. Finally $h=f=0$ implies $S=5/9$, so some pair has $z\ne1/9$. Then $Nv_k\ne0$ by independence, and the last term has positive mass.

For a resolving frame $\sum_i a_iP_i=I$ use each unordered triple with the extra weight $a_ia_ja_k$. Assign the local effects back to their labels, sum, and divide by the common total mass. A resolving frame has an independent triple. Splitting any label into copies with proportional weights preserves the aggregate and divides its effect in those proportions. This follows by multilinearity of the external weight and vanishing on dependent triples.

## 3. Evaluation at the references

At Hesse the only active channel on the independent triples is the polar term. Its columns are orthonormal and every independent triple has determinant $3/8$. On the flagged tetrahedron the only active term is the tilted term at the plane pair. It has $z=1/3$, $D=2/3$, and the projected, rephased neighbor $P_jv_i/x$ is a unit column. The sign choices are orthonormal bases. Thus the two averages are exactly those of the [two-frame calculation](../qutrit-two-frame-interpolation/Result.md#averaging-the-assignments). The Hesse frame has weights $1/3$ and the flagged tetrahedron has plane weights $1/2$ and flag weight one. This proves their stated visibilities.

For Two-Trine let $\omega=\exp(2\pi i/3)$ and take
$$
 v_{aj}=(e_0+\sqrt2\,\omega^j e_a)/\sqrt3,\qquad a=1,2,\quad j=0,1,2
$$
with weight $1/2$ each. Every independent triple contains a pair from one trine and a singleton from the other. The three overlaps squared are $1/3,1/9,1/9$, and $D=4/9$, so only the last term at the same-trine pair survives. Rephase the coordinate axes and choose the order so that the triple reads
$$
 v_{i,j}=e_0/\sqrt3+(1/\sqrt6\mp i/\sqrt2)e_1,\qquad
 v_k=e_0/\sqrt3+\sqrt{2/3}\,e_2 .
$$
Then $l=e_0,m=-i e_1,d=e_2$ and the three assigned columns are orthonormal. The 18 active triples have equal mass. Conditional on occurrence, each label is a singleton with probability $1/3$ and a pair member with probability $2/3$.

Use the orthogonal complement of a ray. One axis is the unused coordinate direction in the other trine. The other is $d_{aj}=(\sqrt2\,e_0-\omega^j e_a)/\sqrt3$. The phase rotation of the unused coordinate through the cube roots leaves the conditional assignment invariant. Hence the compression is diagonal on these two axes. The corresponding diagonal entries are
$$
 \frac{b^2}{3},\qquad
 \frac{(\sqrt{2/3}\,c-1/2)^2+1/12+(\sqrt{2/3}\,b-c/\sqrt3)^2}{3}.
$$
These follow by squaring the two overlaps for a pair member and for a singleton. The second entry is less than $0.058061$ and the first is $0.0588$. Thus all positive costs annihilating the rays have a nonpositive average loss at $1-3(0.0588)=2059/2500$.

For the [six distinct rotated rays](../qutrit-six-offplane/Result.md#construction), [offplane.py](offplane.py) computes the unnormalized aggregate $R_i$ by outward interval arithmetic. The equal external weight is omitted. For each label, $Q_i=I-P_i$, the checker verifies positive trace and positive plane determinant of
$$
 (\alpha-1/1000)(\operatorname{tr}R_i)Q_i-Q_iR_iQ_i,\qquad \alpha=(1-v_H)/3 .
$$
The plane determinant is $((\operatorname{tr}A)^2-\operatorname{tr}(A^2))/2$ since $A$ annihilates the ray. This proves the claimed visibility for every cost on those planes, including the specific costs which defeat the assigned polar and anchored rules.

## 4. Earlier attempt and numerical stress tests

The first globally balanced attempt [interpolate.py](interpolate.py) used the generator vectors in the [earlier restricted calculation](../qutrit-two-frame-interpolation/numerics.py). Apply $\mathcal B$ separately to the three corrected polar columns, and to each common pair orientation with its two tilt signs. More precisely, for the pair in each order use the three plane vectors all expanded from the first ray, with the three flag vectors multiplied by a common sign times $(1,-1,-1)$, respectively. Average over orders and signs. Ignore the common overall factor of two from using $T$ directly in the implementation. This chooses a coherent orientation of the plane vectors across a whole matrix. The raw off-reference extension differs from the earlier mark-by-mark construction.

On the same [Two-Trine costs](../qutrit-interpolation-stress/Result.md), $A_{aj}=P(d_{aj})$, the first balanced attempt has normalized loss strictly between $0.070874$ and $0.070875$. A binary assignment has loss below $-0.023$ by the eigenvalue gap of two of those cost projections. So removing the balance error alone did not suffice. [verify.py](verify.py) evaluates one representative of all 18 active triples, using the interval setup of the [earlier checker](../qutrit-interpolation-stress/two.py). The symmetry of the frame and covariance of the rule give identical losses on the other triples. The three-channel formula in Sections 2–3 fixes this particular failure.

Both constructions were also tested in double precision on the same 10,515 stored and generated frames as in the earlier stress study. The local balance error was below $3\cdot10^{-14}$ in both tests. With equal traces and each label's worst complementary direction, the first rule gave positive average loss above $10^{-8}$ on 9,776 frames. The three-channel rule gave positive average loss on 10,498. Thus interpolation on more reference frames did not improve this overall test. Neither a positive average loss nor a sign change in these numerical diagnostics is a counterexample to N22. These are fixed mixtures, and the contacts might admit many better choices.

## Replay

The first two commands use Python 3.10+ and the standard library only. Run without optimization. All outward interval endpoints have denominator $10^{30}$. The cubic for $T=4+4\cos(\pi/9)$ is $T(T-6)^2=24$ on $(7,8)$, where the left side is strictly increasing. This supplies all polar reference constants. The remaining numerical checks require NumPy and the two sibling directories [qutrit-two-frame-interpolation](../qutrit-two-frame-interpolation) and [qutrit-interpolation-stress](../qutrit-interpolation-stress).

~~~sh
python3 -IS verify.py
python3 -IS offplane.py
python balance.py
python interpolate.py
python three.py
python atlas.py
python -c 'from atlas import scan;from three import generators;scan(generators,"three-atlas.csv")'
~~~

[Exact endpoints](verify.log) · [Exact rotated check](offplane.log) · [Matrix tests](check.log) · [First sample](sample.log) · [First atlas](atlas.log) · [Three-channel sample](three.log) · [Three-channel atlas](three-atlas.log)
