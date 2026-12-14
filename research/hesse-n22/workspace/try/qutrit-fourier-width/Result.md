# A collective tilt missed by the polar eigenbasis of three costs

**Exact negative result.** A basis rule using the polar factor of the Fourier combination of the three costs fails at the Hesse visibility, even if it can reoptimize any pair of columns and relabel freely. This statement concerns independent input triples. It also holds for the usual polar factor of the three input kets, and for mixtures of the two rules. The example is a flag and a qubit tetrahedron. A collective tilt reaches visibility above $4/5$ for these costs, so the example does not refute N22.

## Encoding a ternary assignment

Write $s_i=\operatorname{tr} A_i,\ X_i=s_i I/3-A_i$ and for an ordered triple put $Z=X_0+\omega X_1+\omega^2 X_2$ with $\omega=e^{2\pi i/3}$. For a basis with projectors $R_i$, put $U=R_0+\omega R_1+\omega^2 R_2$. Then
$$
 \sum_i\operatorname{tr}(X_i R_i)=\tfrac23\operatorname{Re}\operatorname{tr}(U^*Z)
$$
by tracelessness. The allowed $U$ are precisely trace-zero special unitaries, because three unit complex numbers summing to zero form an equilateral triangle and the determinant fixes its rotation up to cube roots. The trace norm of $Z$ is an upper bound on this optimization before the factor $2/3$. Try the eigenbasis of its unrestricted unitary polar optimizer. The calculation below identifies an obstruction.

## Exact example

Let $L$ be a plane, $F$ its perpendicular line and $P_1,\ldots,P_4$ tetrahedral qubit projections in $L$, with pair overlaps $1/3$. Give each $P_i$ probability $1/6$ and give $F$ probability $1/3$. Take
$$
 A_i=\tfrac56(L-P_i)+\tfrac16 F,\qquad A_f=\tfrac1{10}L .
$$
Each cost annihilates its contact, and the contacts average to $I/3$. The prices are one and $1/5$ respectively.

Call a basis split if it contains $F$. For two plane labels the eigenvalue gap of their projector difference gives optimal total cost $c_0=(5/6)(1-\sqrt{2/3})$ on the plane. Assigning the flag label to $F$ therefore gives visibility
$$
 1-3c_0/(2+1/5)=1-\tfrac{25}{22}(1-\sqrt{2/3})<99/125<v_H.
$$
This is optimal among all split bases with arbitrary labels. With one tetrahedral and two flag labels the cost is at least $1/10$, giving visibility at most $11/14$. With three tetrahedral labels the cost is at least $c_0+1/6$. With two tetrahedral labels and the flag assigned to a plane column the cost is at least $1/6+1/10$. Constant assignment has visibility zero.

Every independent triple consists of a pair of plane rays and the flag. The ket polar basis is split. For the cost rule place the flag first. In a plane chart the other rays have kets $c e_1\pm s e_2$ where $c^2=(1+1/\sqrt3)/2,\ s^2=1-c^2$. The Fourier combination on $F$ is $-1/10$, and its plane block is
$$
 a I-b\sigma_z+i d\sigma_x,\qquad
 a=1/20,\ b=5/(12\sqrt3),\ d=5\sqrt2/12.
$$
The plane polar unitary is $(aI+i d\sigma_x)/\sqrt{a^2+d^2}$ since multiplication on the left by its adjoint gives eigenvalues $\sqrt{a^2+d^2}\pm b>0$ of a Hermitian matrix. The plane unitary has no eigenvalue $-1$, so every eigenbasis is split. Permuting slots multiplies $Z$ by a cube root or takes an adjoint up to such a factor. This preserves the splitting conclusion.

If one keeps the flag fixed and rotates the other columns the basis is still split. If one keeps a plane column fixed, every cost is diagonal on the residual plane in the chart of the original other plane ray and the flag. For any assignment the resulting cost is a convex combination of two split costs with the same assigned prices. No such rotation helps.

Instead put $t=7/8,\ z=t e_2+\sqrt{1-t^2}e_f$. Assign $(e_1\pm z)/\sqrt2$ to the corresponding plane rays, and assign $-\sqrt{1-t^2}e_2+t e_f$ to the flag. The cost is
$$
 \tfrac56(s-ct)^2+\tfrac4{15}(1-t^2).
$$
The [rational check](proof.log) gives visibility above $4/5$. This motion changes all three columns.

## Replay

~~~sh
python3 -IS verify.py
python scan.py
python rotate.py
~~~

Only the first command is used in the proof. [scan.log](scan.log) and [rotate.log](rotate.log) are floating diagnostics on five phased SICs and the 237 archived cases in [the biased-cost search](../qutrit-d2-biased-master/Result.md). The first half of each row lists maximum visibilities and the second half uses determinant-squared sampling with the price sum in the weight. The scan columns are ket polar, Fourier polar, best of both per triple and unrestricted trace-norm upper bound for the fixed triples. The rotation run reoptimizes the two remaining columns for each choice of a spectator and omits the upper bound. Triples in the numerical maxima include singular ones. The nearby six-ray case first/2001 missed the target even under the two-column updates. Its small coherent perturbation and duplicated flag are not used in the exact example.
