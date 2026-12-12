# A full neighborhood at the exact qutrit Hesse threshold

**Exact, computer-assisted.** Write \(t=(1+4\cos(\pi/9))/6,\ \alpha=(1-t)/3\). Let \(P_i\) be the nine Hesse projectors. All statements allow a common unitary rotation and permutation.

1. For every nine-outcome POVM E with
   \[
   \left(\sum_i\|E_i-P_i/3\|_F^2\right)^{1/2}\le 1/270,
   \]
   the measurement \(D_t(E)_i=t E_i+\alpha\operatorname{tr}(E_i)I\) is a mixture of labelled orthonormal-basis measurements. All positive ranks and all changes in effect traces compatible with this hypothesis are allowed. The construction uses 72 Hesse polar bases and nine constant assignments.
2. Suppose unit rays \(X_i\) (written as projectors) have \(\max_i\|X_i-P_i\|_{\rm op}\le 1/50\). For any costs \(A_i\succeq0,\ A_iX_i=0\), some Hesse polar basis in a common rotation has nonpositive total loss at t. No trace balance, isotropy or tight-frame assumption on these rays is needed.

Statement 2 concerns the dual contacts. Statement 1 concerns the actual input measurement. The sizes of the two neighborhoods have different meanings. Neither includes arbitrary distant configurations.

## Replay

The finite calculation uses only [verify.py](verify.py), Python's standard library and assertions. Run from this directory.

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/verify.py"
~~~

The [exact log](exact.log) gives 55 positive and 17 negative eigenvalues for a shifted rational matrix. The [floating discovery script](rank.py) and [diagnostic](rank.log) use NumPy and are separate. To reproduce them use `python3 rank.py`.

## 1. The 72 measurements

Use unit representatives of the cyclic shifts of \((1,-\omega^k,0)/\sqrt2\), for \(\omega=e^{2\pi i/3}\), \(k=0,1,2\). Put \(Q_i=I-P_i\). For each independent triple J let V be its column matrix, \(G=V^*V\), and \(R_{Ji}\) the projectors onto the columns of \(VG^{-1/2}\) with their indicated labels. Put \(R_{Ji}=0\) outside J, and \(n_{Ji}=1_{i\in J}\).

By the [polar calculation](../qutrit-sharp-polar/Result.md), each such triple has determinant \(3/8\) in its Gram matrix and \((\operatorname{tr}\sqrt G)^2=T=3+6t\). The squared diagonal overlaps are \(T/9=t+\alpha\). Define the Hermitian matrix tuples
\[
 L_{Ji}=R_{Ji}-n_{Ji}(tP_i+\alpha I),\qquad
 B_{Ji}=L_{Ji}+3Q_i L_{Ji}Q_i .
\]
Thus L has trace zero and vanishing P block at each slot. B multiplies its plane block by 4 and leaves the off-diagonal blocks unchanged.

Equip Hermitian tuples with the real Hilbert–Schmidt inner product. Let \(\mathcal W\) consist of tuples Z satisfying
\[
 \operatorname{tr}Z_i=0,\qquad P_i Z_i P_i=0,\qquad \sum_i[P_i,Z_i]=0 .
\]
The first two conditions give \(9\cdot7=63\) dimensions. The last condition removes eight. Indeed within those 63 dimensions it takes the orthogonal complement of the tuples \(([K,P_i])_i\) for traceless skew-Hermitian K. These have dimension eight because the \(P_i\) span the Hermitian matrices (their trace Gram has diagonal 1 and off-diagonal \(1/4\)), hence only scalars commute with all of them. In particular \(\dim\mathcal W=55\).

The B rows belong to \(\mathcal W\). For the commutator condition, the polar basis maximizes the sum of the three overlaps for its assigned labels by Section 5 of the polar calculation. Differentiating under a common unitary variation gives \(\sum_i[P_i,R_{Ji}]=0\). The plane rescaling preserves that identity.

## 2. Finite frame estimate

The exact calculation verifies
\[
 \sum_J B_J=0,\qquad
 \sum_J\langle B_J,Z\rangle^2\ \ge\ (9/10)^2\|Z\|_F^2
 \quad(Z\in\mathcal W).
 \tag{1}
\]
Here is how to check the computation.

* Arithmetic uses \(\omega^2=-1-\omega\) and \(T^3=12T^2-36T+24\), with \(31/4<T<194/25\). All vectors are first represented without \(1/\sqrt2\). With \(H=2G\) define \(U=4H+(T-6)I,\ C=4H+4(T-3)I\).
* The characteristic identity for \(\sqrt G\) gives \(\sqrt G (G+eI)=\sqrt T G+\sqrt{3/8}\,I\), where \(e=(T-3)/2\). Since \(\sqrt{3/8}/\sqrt T=(T-6)/8\), the polar columns are the columns of \(Y=(\sqrt2 V)C\operatorname{adj}U\) divided by \(\sqrt{2T}\det U\). With \(D=2T(\det U)^2\) the program checks \(Y^*Y=DI\) and the same D for each J.
* In the code P denotes twice the reference projector. W is \(36D L_{Ji}\), so \(8W-3(PW+WP)=72D B_{Ji}\). There are 72 triples and 24 occurrences per slot. The program checks the zero sum in this ring, as well as the slot trace and vanishing P block.
* Form the real Gram matrix \(K_{JH}=\langle B_J,B_H\rangle\). Bounding T by 150 rational bisections gives an enclosure of each entry after division by \((72D)^2\). The program rounds to a multiple of \(10^{-6}\) and verifies an absolute error at most \(10^{-6}\) for each entry, hence spectral error at most \(72/10^6\).
* Subtract \(41I/50\) from this rounded matrix and multiply by \(10^6\). Fraction-free symmetric elimination checks every division exactly and finds all leading determinants nonzero. Their consecutive ratios have 55 positive and 17 negative signs, giving the inertia by congruence. Therefore K has at least 55 eigenvalues above \(41/50-72/10^6>81/100\). Its row vectors belong to the 55-dimensional space already identified, so the positive singular values give (1).

## 3. Direct construction for input effects

Rotate E to minimize its squared tuple distance to \((P_i/3)_i\), and undo the rotation on all measurements at the end. Write \(\epsilon\) for this minimum distance. Stationarity gives \(\sum_i[P_i,E_i]=0\). Set
\[
 \ell_i=\operatorname{tr}(Q_i E_i),\quad d_i=\ell_i/2,\quad d=\sum_i d_i .
\]
Use weight \(d_i\ge0\) on the constant assignment to i. Cauchy–Schwarz gives \(d\le\sqrt{18}\epsilon/2\le3\epsilon\).

Decompose each remaining transverse component as
\[
 O_i=P_i E_i Q_i+Q_i E_i P_i,\qquad H_i=Q_i E_i Q_i-d_i Q_i.
\]
Then \(Z=t(O+4H)\in\mathcal W\) and \(\|Z\|_F\le4t\epsilon\), since O and H are orthogonal projections of the deviations onto the off-diagonal and traceless plane blocks. By (1) there exist real coefficients c with \(\sum c_J B_J=Z,\ \|c\|_2\le (10/9)\|Z\|_F\). Use the minimum-norm solution. It has zero sum since the constant vector lies in the kernel. Because \(t<4/5\) and \(\epsilon\le1/270\),
\[
 \|c\|_\infty\le(10/9)4t\epsilon <(1-d)/72 .
\]
Use the nonnegative weights \((1-d)/72+c_J\) on the 72 bases. Undoing the plane rescaling gives \(\sum c_J L_J=t(O+H)\), and \(\sum L_J=0\).

To verify exact matching, apply \(F_i\mapsto F_i-\operatorname{tr}(F_i)(tP_i+\alpha I)\) separately to each slot. A polar basis maps to its L row. A constant assignment to i contributes just \(t(I-3P_i)\) there. Thus the mixture maps to \(t[O_i+H_i+d_i(I-3P_i)]=t(E_i-\operatorname{tr}(E_i)P_i)\), exactly the image of \(D_t(E)_i\). Both tuples sum to I. Their difference must be a tuple of scalar multiples of \(tP_i+\alpha I\) summing to zero. These nine matrices are independent by invertibility of \(D_t\) and independence of the \(P_i\). This proves the first assertion.

## 4. Arbitrary directional costs near Hesse

Minimize \(\sum_i(1-\operatorname{tr}P_i X_i)\) over a common rotation of the new rays and costs. Let \(e_i=1-\operatorname{tr}P_i X_i,\ E_*=\sum_i e_i\le9/2500\) by the distance hypothesis. The off-diagonal tuple \(F_i=P_i X_i Q_i+Q_i X_i P_i\) lies in \(\mathcal W\) by stationarity. Its squared norm is \(2\sum_i e_i(1-e_i)\le2E_*\).

Let \(a_i=\operatorname{tr}(P_i A_i)\), \(a=\sum a_i\). Form Z by taking the off-diagonal blocks of \(A_i\) and one quarter of their traceless plane blocks, all relative to \(P_i\). Let \(Z_0\) be its orthogonal projection onto \(\mathcal W\). Since \(A_i X_i=0\),
\[
 -\langle F,Z_0\rangle=-\langle F,Z\rangle
 =2\sum_i (1-e_i)a_i\ \ge\ 2(1-E_*)a .
\]
This follows by taking the trace against \(A_i\) in \(P_i X_i+X_i P_i-2P_i X_i P_i\). In particular \(2(1-E_*)a\le\sqrt{2E_*}\|Z_0\|_F\).

The loss on J is
\[
 b_J=\sum_{i\in J}\operatorname{tr}[A_i(R_{Ji}-\alpha I)]
     =\langle B_J,Z_0\rangle+t\sum_{i\in J}a_i.
\]
If all losses were positive, their sum would be \(24ta>0\). Write \(h_J=\sum_{i\in J}a_i\). Since \(0\le h_J\le a\) and \(\sum h_J=24a\), (1) gives
\[
 (9/10)^2\|Z_0\|_F^2
 \le\|b-th\|_2^2\le(24ta)^2+24t^2a^2=600t^2a^2 .
\]
Combining the two bounds would require \(2(9/10)^2(1-E_*)^2\le600t^2 E_*\), whereas the reverse strict inequality holds even at \(E_*=9/2500\) and \(t=4/5\). This proves the second assertion.
