# A sharp polar triple theorem with Hesse equality

**Exact analytic result.** Let \(v_i\in\mathbb C^3\) be unit columns, \(P_i=v_iv_i^*\), and suppose \(\sum_i p_iP_i=I/3\), with at most nine positive probabilities. Work on the positive slots. Put
\[
 t_H=\frac{1+4\cos(\pi/9)}6,\qquad T=3(1+2t_H)=4+4\cos(\pi/9),
 \qquad \nu=\sum_{i,j}p_i p_j|\langle v_i,v_j\rangle|^4-\frac16.
\]
There are three distinct slots with invertible column matrix V and Gram matrix G for which
\[
 (\operatorname{tr}\sqrt G)^2\ \ge\ T+\nu .
 \tag{1}
\]
If \(\nu>0\) the inequality is strict. The maximum over independent triples of the left side equals T exactly for Hesse, up to unitary, phases and permutation.

In particular the maximum over labelled orthonormal bases of the sum of squared overlaps with the assigned columns is at least \(1+2t_H+\nu/3\), and the minimum of this maximum over the contact systems is \(1+2t_H\), attained only at Hesse. This reaches the full conjectured visibility **for equal isotropic costs** \(A_i=a(I-P_i)\) and improves the [previous polar estimate](../qutrit-projected-sos/Polar.md). The [unrestricted contact criterion](../qutrit-three-quarters/Result.md) also allows arbitrary positive matrices on those planes. The distinction matters in the last step.

## 1. Two moment operators

Draw three labels independently with probabilities p. Write x,y,z for their cyclic squared overlaps, \(S=x+y+z\), and \(B=G_{12}G_{23}G_{31}\) for the complex cyclic product. The Gram determinant is \(D=1-S+B+\overline B\). Repetitions give zero determinant. Define the positive operators
\[
 M=\mathbb E(P_i\otimes P_i),\qquad N(H)=\mathbb E[P_i\operatorname{tr}(P_i H)] .
\]
Use the Hilbert–Schmidt inner product for N. Both have trace one and squared trace moment \(\operatorname{tr}M^2=\operatorname{tr}N^2=\mathbb E x^2=1/6+\nu\). The symmetric tensor square has dimension six, so \(\nu\ge0\). Also \(x^2\le x\) and \(\mathbb E x=1/3\), so \(\nu\le1/6\).

For a positive operator of trace b and second moment c, Cauchy–Schwarz on the eigenvalues gives third moment at least \(c^2/b\). For N remove the eigenvector I of eigenvalue \(1/3\) before applying this bound. Hence
\[
 \operatorname{tr}M^3\ge(1/6+\nu)^2,\qquad
 \operatorname{tr}N^3\ge1/27+\tfrac32(1/18+\nu)^2 .
\]
Now \(\mathbb E B^2=\operatorname{tr}M^3\) and \(\mathbb E |B|^2=\operatorname{tr}N^3\) by multiplying out the three independent factors. Conditioning on the first pair gives \(\mathbb E[B\mid i,j]=x/3\). Any two of x,y,z have product expectation \(1/9\) by conditioning on their common slot. Thus
\(\mathbb E(1-S)^2=1/6+3\nu\) and \(\mathbb E[(1-S)B]=1/9-(1/6+\nu)\). Squaring D gives the central estimate
\[
 \mathbb E D^2=2(\operatorname{tr}M^3+\operatorname{tr}N^3)-1/18-\nu
 \ \ge\ 1/12+5\nu^2 .
 \tag{2}
\]

## 2. Weighting by the determinant

The conditional mean \(\mathbb E[D\mid i,j]=(1-x)/3\) gives
\[
 \mathbb E D=2/9,\qquad \mathbb E[D(S-3/4)]=-\nu .
 \tag{3}
\]
Also \(\mathbb E(x-1/4)^2=1/16+\nu\). Equal slots alone contribute \((9/16)\sum p_i^2\ge1/16\). Therefore
\[
 \mathbb E[D(S-3/4)^2]\le9\mathbb E[D(x-1/4)^2]
 =3\mathbb E[(1-x)(x-1/4)^2]\le3\nu .
 \tag{4}
\]
This is where nine slots matter.

## 3. Comparing with the polar threshold

Put \(t=\operatorname{tr}\sqrt G\), so \(t^2\in[3,9]\). Squaring the second elementary symmetric function of the square roots of the three eigenvalues gives
\[
 ((t^2-3)/2)^2=3-S+2t\sqrt D .
\]
For \(r\ge\sqrt3\), the derivative of \(\big(((r^2-3)/2)^2-3+S\big)/(2r)\) is
\((3(r^2-1)^2-4S)/(8r^2)\ge0\), strictly positive for \(r>\sqrt3\). Hence \(t^2\le U\) implies
\[
 4U D\le (S-3/4+b(U))^2,\qquad b(U)=U(U-6)/4 .
 \tag{5}
\]
Here and below \(U=T+\nu\). The triple-angle identity gives \(T(T-6)^2=24\) and \(31/4<T<194/25\). Write \(b=b(T)\). Then \(b^2=3T/2,\ b>3\), and \(b\le b(U)\le b+(5/2)\nu\) since \(U<8\).

Suppose all independent triples satisfy \(t^2\le U\). Multiply (5) by D and average, including the singular triples whose contributions vanish. By (2)–(4),
\[
 4(T+\nu)(1/12+5\nu^2)
 \le (2/9)(b+(5/2)\nu)^2-2b\nu+3\nu .
\]
Subtracting the right side from the left gives
\[
 (8b/9-8/3)\nu+(20T-25/18)\nu^2+20\nu^3.
\]
This is positive when \(\nu>0\). If \(\nu=0\), equality is required throughout, and (5) must be tight on every independent triple. This proves (1).

## 4. Equality classification

If the maximum is T, then \(\nu=0\). The diagonal estimate in Section 2 forces exactly nine weights \(1/9\) and all off-diagonal squared overlaps \(1/4\). By equality in (5) each distinct triple has determinant either zero or \(b^2/(4T)=3/8\). For any pair the sum of the nine determinants over the third slot is \(9(1-1/4)/3=9/4\). Exactly six choices have positive determinant. Thus every pair has exactly one other distinct ray in its span.

Choose such a dependent triple. Its sum of projectors has trace 3, squared trace moment \(9/2\), and rank two, hence is \(3I/2\) on its plane. In a suitable orthonormal coordinate system the three rays are \((1,-\omega^k,0)/\sqrt2\), where \(\omega=e^{2\pi i/3}\). Indeed their column Gram is \(3/2\) times a rank-two projection with equal diagonal entries, so diagonal phases on the columns can match its one-dimensional kernel to the displayed triple's kernel. Matching Gram matrices gives an isometry.

Each other ray has plane projection of squared length \(1/2\) by summing its three overlaps. Equal overlaps with the three displayed rays force the product of its first coordinate and the conjugate of its second to vanish, by the Fourier coefficients on the three roots of unity. By the frame sum exactly three of the remaining rays use each coordinate axis in that plane. Within each group the phases are separated by \(2\pi/3\) since the squared overlaps are \(1/4\). Thus the other groups are \((0,1,-a\omega^k)/\sqrt2\) and \((-b'\omega^k,0,1)/\sqrt2\) for unit phases a and \(b'\). The pair at \(k=0\) in the first two groups must have its dependent third ray in the last group, by the positions of the zero coordinates. Its determinant condition is \(ab'\omega^k=1\). Reindex and phase the third coordinate to remove both shifts. These are precisely the Hesse rays.

Conversely, for these rays, triples within one group have zero determinant, those with two in one group and one in another have determinant \(3/8\), and a triple using all groups has determinant \(|1-\omega^{i+j+k}|^2/8\). These follow by expanding the column determinants. Thus (5) is tight at \(U=T\) on every independent triple.

## 5. Scores and scope

The polar columns \(VG^{-1/2}\) give assigned squared overlaps \((\sqrt G)_{ii}^2\), with sum at least \(t^2/3\). At Hesse this bound is sharp even over all bases. Indeed for an independent triple the diagonal of \(\sqrt G\) is constant \(q=t/3\) since the diagonals of \(I,G,G^2\) are constant and spectral interpolation expresses \(\sqrt G\) as a quadratic polynomial in G. The matrix \(Y=q\sqrt{VV^*}\) dominates each assigned projector since \(v_i^*Y^{-1}v_i=(\sqrt G)_{ii}/q=1\). Hence every basis with those assignments scores at most \(\operatorname{tr}Y=t^2/3\). Dependent assignments, including repetitions, score at most two by projection onto their common span.

For \(A_i=a(I-P_i)\) the loss at visibility v is a times \(1+2v\) minus a times the squared-overlap sum. Consequently the theorem excludes strict loss through \(v=t_H+\nu/6\). More generally if \(A_iP_i=0,\ 0\preceq A_i\preceq L I\), and the sum of the three smallest traces is s, a sufficient condition for exclusion at \(t_H\) is
\[
 L(3-(T+\nu)/3)\le(1-t_H)s/3 .
\]
This follows by bounding each cost by L times its squared sine error. The general cost case remains open.

## Optional arithmetic checks

The proof above is analytic. [check.py](check.py) tests (2)–(4) using real and complex rational frames, brackets T by rational endpoints and enumerates all 504 ordered distinct Hesse triples in the Eisenstein integers. [Log](check.log). With the sibling experiments in place run

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/check.py"
~~~
