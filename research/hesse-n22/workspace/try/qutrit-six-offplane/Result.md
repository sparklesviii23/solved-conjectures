# An extreme six-contact obstruction to polar and anchored assignments

**Exact negative result for a proposed strategy.** There is an equal-weight extreme rank-one qutrit POVM on six distinct rays, with positive costs on the complementary planes, for which the following classes of labelled bases all have strictly positive loss at $v_H=(1+4\cos(\pi/9))/6$.

- Any assignment using at most two labels.
- Any orthonormal basis containing a contact ray, with any assignment. This includes all anchored Löwdin choices and allows the other two columns to be chosen optimally for the costs.
- The polar factor of any triple of contact columns with its corresponding labels, even after independent rephasing and arbitrary strictly positive rescaling of the columns. For a singular triple allow any unitary polar completion.

In fact every such loss exceeds $1/4000$. A concrete basis outside these classes has loss below $-3/500$. These statements also hold at $79313/100000$. Hence the example precludes closing the theorem with just these families of tests, even with cost-dependent choices among them. It is fully consistent with N22 and the [balanced six-contact theorem](../qutrit-six-balanced/Result.md).

## Replay

The proof below uses only the rational comparisons in [verify.py](verify.py). Run the first command with Python 3.10+ without optimization. The second command is an optional numerical diagnostic using NumPy.

~~~sh
python3 -IS verify.py
python numeric.py
~~~

See [exact bounds](exact.log) and [numerical checks](numeric.log). The numerical check minimizes the other two columns for all 1,296 combinations of a contact first ray and three labels, and samples 10,020 reweighted polar factors.

## Construction

Let $f=e_2$, $H=I-P(f)$, $P(v)=vv^*$, $\omega=\exp(2\pi i/3)$ and
$$
 v_0=e_0,\qquad v_{k+1}=(e_0+\sqrt2\,\omega^k e_1)/\sqrt3
 \quad(0\le k<3),\qquad v_4=v_5=f .
$$
The first four rays form a tetrahedron in the plane $H$. Their projections sum to $2H$ and their pairwise squared overlaps are $1/3$. Take $b=1/5$, $c=3/25$ and
$$
 A_i=H-P(v_i)+bP(f)\quad(i<4),\qquad A_4=A_5=cH.
$$
Write $\varepsilon=1/100000$ and $t=\sqrt{1-\varepsilon^2}$. For $j=0,1$, let $U_j$ be the identity outside $\operatorname{span}(v_j,f)$ and set
$$
 U_j v_j=t v_j+\varepsilon f,\qquad U_j f=-\varepsilon v_j+t f.
$$
Rotate the rays with indices $j,j+4$ by $U_j$ and conjugate those two costs by $U_j$. Keep indices 2 and 3 unchanged. Write the new data as $\widetilde v_i,\widetilde A_i$. This is the final example. The coefficient of each ray projection in the measurement is $1/2$.

Each rotation preserves the sum of its pair of projections. Therefore the new projections sum to $2I$. The costs are PSD, annihilate the assigned rays and have eigenvalues $1,b$ or $c,c$ on their complementary planes. The six projections are linearly independent. In a real linear dependence, looking at the plane-to-flag entries forces equal coefficients within each rotated pair since $v_0,v_1$ are independent. Compression to the plane now gives a linear dependence among the four tetrahedral projections. Their Hilbert–Schmidt Gram matrix has diagonal one and off-diagonal $1/3$, so all coefficients vanish. In particular all rays are distinct. This also proves extremality, since a two-sided perturbation of a rank-one effect must be supported on its ray.

## Bounds before rotation

Let $\alpha=(1-v_H)/3$. Loss is $\sum_\ell (\langle u_\ell,A_{i(\ell)}u_\ell\rangle-\alpha\operatorname{tr} A_{i(\ell)})$ on the three orthonormal columns $u_\ell$. Call labels 0 through 3 plane labels and 4 and 5 flag labels. Before rotation the traces are $p=1+b$ and $s=2c$ respectively.

If all labels are plane labels, select any omitted plane index $m$. Put $\bar P=(2H-P(v_m))/3$. On the plane, $P(v_j)-\bar P$ for $j\ne m$ is traceless with squared Hilbert–Schmidt norm $4/9$, by the pairwise overlaps. Therefore $P(v_j)\preceq\bar P+(\sqrt2/3)H$. The sum of the three assigned overlaps with the columns is at most $1+2\sqrt2/3$. The total cost is at least $1-2\sqrt2/3+b$. The argument includes repetitions.

With three flag labels the cost is $s$. With one plane and two flag labels the cost is at least $c$, since the two flag columns have combined plane weight at least one. With two copies of one plane label and one flag, the cost is at least $p-\lambda_{\max}(A_i-cH)=b+c$.

It remains to consider two distinct plane labels $i,j$ and one flag. Suppose a basis column is in the plane. If assigned a flag, its cost is $c$, and the plane labels pay at least $b$ in total flag weight. Otherwise call the column $u$ and its label $i$. The remaining columns span the orthogonal line in the plane and the flag line. The costs of $j$ and the flag are diagonal after compression to this two-dimensional space. Their minimum combined cost is $\min\{|\langle v_j,u\rangle|^2,b+c\}$. Adding the first column gives at least
$$
 \min\{1-\lambda_{\max}(P(v_i)-P(v_j)),b+c\}
 =\min\{1-\sqrt{2/3},b+c\}.
$$
If a basis contains the flag line it also contains a plane column. After subtracting the trace terms all these lower bounds exceed $7/5000$, as [checked exactly](exact.log). For the two-distinct-plane case the hypothesis on a basis column is essential.

## Passing to six distinct rays

The rotations have $\|U_j-I\|\le2\varepsilon$, so the operator error of each cost is at most $4\varepsilon$ and traces do not change. The change of total loss for any fixed assignment is at most $12\varepsilon$.

Suppose some basis column can be moved to a unit vector in the plane or the flag line by a displacement at most $1/3000$ after rephasing. The minimal rotation taking it there moves each column by at most that amount. This follows by performing a real rotation in the two-vector span with nonnegative inner product. The change in the expectation of any effect $0\preceq A\preceq I$ is bounded by the operator distance of the two rank-one projections, hence by the vector displacement. All reference costs satisfy this bound. Thus the loss exceeds
$$
 7/5000-12\varepsilon-3/3000>1/4000 .
$$
Every anchor is within $2\varepsilon$ of its original ray. This proves the anchored claim, and the previous unrestricted cases also settle all repeated-label and all-plane assignments.

For the polar claim only a triple with two distinct plane labels and one flag still needs a bound. Let $V$ be the corresponding unrotated column matrix. Then $\sigma_{\min}(V)=\sqrt{1-1/\sqrt3}>3/5$. Write $\widetilde V=(I+E)V$. We have $\|E\|_F<6\varepsilon$ by the three column bounds. Let $D$ be any positive diagonal matrix. Right column phases have no effect on the resulting projections. The polar factor of $VD$ has a flag column by block orthogonality.

For completeness, write $(I+xE)VD=W(x)B(x)$, $0\le x\le1$, with $W$ unitary and $B$ positive definite. The factors are differentiable since the matrices stay invertible. Set $K=W^*W'$, $L=W^*E(I+xE)^{-1}W$. Differentiation and subtraction of the adjoint give
$$
 KB+BK=LB-BL^* .
$$
In a basis diagonalizing $B$, each $K_{ij}$ is $(L_{ij}\lambda_j-\overline{L_{ji}}\lambda_i)/(\lambda_i+\lambda_j)$. Hence $\|K\|_F\le2\|L\|_F$. Integration gives
$$
 \|W(1)-W(0)\|_F\le 2\|E\|_F/(1-\|E\|)<13\varepsilon<1/3000 .
$$
The estimate is uniform over all strictly positive diagonal weights. No singular-value lower bound on $VD$ was used. This finishes the loss lower bound.

## A winning assignment

Use plane labels 2 and 3. Rephase $v_3$ to make $\langle v_2,v_3\rangle=1/\sqrt3$. Write $e_\pm$ for the unit vectors proportional to $v_2\pm v_3$. For $q=1/8$ take
$$
 u_{2,3}=e_+/\sqrt2\ \pm\big(\sqrt{1/2-q}\,e_-+\sqrt q\,f\big),
 \qquad u_4=\sqrt{2q}\,e_--\sqrt{1-2q}\,f .
$$
They are orthonormal. This is a [tilted tetrahedral basis](../qutrit-two-frame-interpolation/Result.md) with a rational tilt parameter. Direct evaluation before rotation gives loss
$$
 1-\sqrt{2/3}\sqrt{1-2q}-(1+1/\sqrt3)q+2(b+c)q-\alpha(2p+s).
$$
Allowing an additional $12\varepsilon$ still gives less than $-3/500$. Thus the same three columns solve these costs. In particular a method using only pointwise upper bounds for polar and anchored losses, together with the binary and positivity tests, needs an additional class of basis tests to succeed on all six-contact frames.
