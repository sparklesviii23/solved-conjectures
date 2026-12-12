# Conditional matrix squares for unrestricted qutrit projective simulation

**Theorem, exact and computer-assisted.** Every finite measurement \((E_i)\) on complex three-space admits a convex mixture of labelled orthonormal-basis measurements giving
\[
 V E_i+(1-V)\operatorname{tr}(E_i)I/3,\qquad V=149/200=0.745.
\]
There are no restrictions on weights, phases, ranks or the number of outcomes. This improves the [37/50 bound](../qutrit-larger-grams/Result.md).

## Exact replay

Keep the sibling experiments in place. From this directory use Python 3.13 or a compatible interpreter with the standard library only.

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/verifyk.py" "$D/k745.gz"
python3 -IS "$D/auditk.py" "$D/k745.gz"
~~~

The [integer data](k745.gz) give [exact net](replay745.log)
\[
 \frac{1949935208669334394803}{32707392293778227200}>59.61
\]
in certificate units. The [additional checks](audit745.log) include the off-diagonal and diagonal terms described below, contractions, frame cancellations and rejected mutations.

## 1. Framework

Use the [separation and cancellation argument](../qutrit-three-weights/Result.md), [quartic probability multipliers](../qutrit-weight-four/Result.md), and [four-contact tests](../qutrit-four-gram/Result.md). Here \(\alpha=(1-V)/3\) and \(R=1/\alpha-2\). The argument works with any \(0<V<1\) for which the checker accepts the data. A strict separator gives at most nine positive contacts. Pad with copies at zero weight to get nine. The unit columns \(v_i\), projectors \(P_i=v_iv_i^*\), weights \(u_i\), costs \(A_i\), traces \(s_i\) and mean M satisfy
\[
 \sum_i u_i=9,\quad \sum_i u_iP_i=3I,\quad 0\le u_i\le3,\quad
 A_i\succeq0,\quad A_iP_i=0,\quad s_i=\operatorname{tr}A_i,\quad
 s_i\le R s_j,\quad M=\sum_i u_i s_i/9>0 .
\]
The assumed loss \(\sum_b[\operatorname{tr}(A_{j_b}R_b)-\alpha s_{j_b}]\) is strictly positive on every labelled basis. The three-contact test uses geometry parameters 12, 10, 6 with side parameter 6, the 290 signed coefficients and no trace interval. The four-contact part uses degree 4 throughout. All original blocks, charges and zero identities are as at 37/50.

The first addition multiplies some four-contact positive blocks by a two- or three-column principal Gram determinant. Each such determinant is nonnegative, so the argument for the T, B and S blocks is unchanged. The [checker](verifyk.py) computes every determinant by signed permutations. The second addition is described next.

## 2. Positive squares over all completions of a fixed pair

Fix distinct slots i,j. Let K be the set of the remaining seven slots. Write \(G_{kl}=v_k^*v_l\). For each \(k\in K\) take a column \(f_k\) built on the ordered triple i,j,k. It may also be scalar, in which case a scalar output can multiply I. The following two matrices are positive semidefinite,
\[
 \begin{split}
 H_0&=\left(\sum_{k\in K}u_k f_k\right)\left(\sum_{l\in K}u_l f_l\right)^*,\\
 H_1&=\sum_{k\in K}u_k f_k f_k^*
     -\tfrac13\sum_{k,l\in K}u_ku_l G_{kl} f_k f_l^*.
 \end{split}
\]
Indeed let D have columns \(\sqrt{u_k}v_k\) and F have columns \(\sqrt{u_k}f_k\), both restricted to K. Then \(DD^*\preceq3I\) by completeness, hence \(D^*D\preceq3I\). Now \(H_1=F(I-D^*D/3)F^*\). No independence of the choices of k and l is needed.

In each block use the same coefficient matrix on all k,l. It is checked positive definite by integer elimination, so it is a sum of real outer products. Each outer product forms a linear combination of the generators for \(f_k\). These generators are overlap monomials times a column, a conjugate cross product or a scalar, just as in the four-contact proof. The integer e indexing the type of square is 0 or 1. Under a phase change on k the generator gains the phase to power e. This choice makes the products phase invariant, with \(G_{kl}\) used in type 1.

Apply the following linear functions to the resulting H, then multiply by \(u_i u_j\) and sum over ordered distinct i,j.

* S gives \(\operatorname{tr}(A_iH)\).
* B gives \(\operatorname{tr}((A_j-A_i)H)+[(1-2\alpha)s_i-\alpha s_j]\operatorname{tr}H\).
* R gives \(H(s_i-s_j/R)\) with scalar H.

Each function is nonnegative on positive H. For B diagonalize H and use a basis assigning the eigenvector to j and its complementary plane to i, for each eigenpair in turn. Thus the sum L of all the new tests is nonnegative.

## 3. Keeping the diagonal

Put \(c_0=1,\ c_1=-1/3\). For \(k\ne l\) the expansion gives
\[
 u_i u_j u_k u_l\, c_e G_{kl}^e f_k f_l^*
\]
on ordered distinct quartets, with the exponent zero interpreted as 1. For \(k=l\), including the first term of \(H_1\), it gives
\[
 u_i u_j (e u_k+c_e u_k^2) f_k f_k^* .
\]
The latter contribution belongs to the triple calculation with exponent tuples 111 and 112. Both contributions use the same Gram entries. These two parts need only be nonnegative in sum. The checker accumulates the diagonal part directly into the triple cost coefficients before projecting or estimating any errors. The search used auxiliary variables for these coefficients. None are needed in the proof.

In the off-diagonal part Hermitian symmetrization is valid because the sum includes both orders of k,l. More explicitly, exchanging two generator indices and exchanging k,l takes the adjoint, since \(G_{lk}=\overline{G_{kl}}\). Thus one lower triangle of the real symmetric block with doubled off-diagonal entries suffices. Products may have nine overlap factors before taking a trace and ten after. The [single-occurrence contraction](../qutrit-four-gram/Result.md) still works for every transferred term because the checker tests the incidence counts individually. The triple expressions remain within the base-16 exponent representation. None of these additions changes the ternary-effect constraints.

## 4. Conclusion

In the two inequalities of the four-contact proof include the diagonal and off-diagonal terms respectively on the left. Add the inequalities before using positivity of the new tests. The signed transfer Y cancels, giving
\[
 84\delta M+L_3+L_4+L\le(D_3+D_4)M .
\]
Here \(L_3,L_4\) are the corrected original tests including the extra principal-minor blocks, and both are nonnegative. The triple charge \(D_3\) is the ten-term bound of the quartic proof. The quartet charge is
\[
 D_4=9\cdot8\cdot7\cdot6(9/8)^3(e_0+2e_1+2e_2/9),
\]
with absolute coefficient sums \(e_0,e_1,e_2\) for cost, completeness and equal traces, respectively. Their use is exactly as in Section 4 of the four-contact proof. The positive rational number in the replay is \(84\delta-D_3-D_4\). Since \(M>0\), this is a contradiction.

## Numerical diagnostics

The [floating fit](k745.log) supplied a candidate, using [principal minors](../qutrit-four-minors/minors.py) and [conditional squares](kernels.py). The [block traces](sizes745.log) are only descriptive. To repeat the fit use a scratch copy with NumPy, SciPy, highspy and Clarabel. Omit the compiler command and DYLIB assignment away from macOS.

~~~sh
export PYTHONPATH=../qutrit-four-minors:../qutrit-independent-labels:../qutrit-four-gram:../qutrit-mean-fields:../qutrit-color-blocks:../qutrit-gram-stream:../qutrit-weight-five:../qutrit-weight-four:../qutrit-three-weights:../qutrit-anchor-lift:../qutrit-anchor-weights:../qutrit-nested-anchor:../qutrit-schur:../qutrit-gram-higher:../qutrit-cost-quadratic:../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
cc -O3 -dynamiclib ../qutrit-anchor-weights/scatter.c -o ../qutrit-anchor-weights/scatter.dylib
export DYLIB=../qutrit-anchor-weights/scatter.dylib
UNIT=2 MINORS=1 SAVE=k745 IT=70 python kernels.py 4 0 .745 .4 12 10 6
python packk.py k745.npz gen745.gz 4 0 .745 .4 12 10 6
python sizes.py k745.gz
~~~
