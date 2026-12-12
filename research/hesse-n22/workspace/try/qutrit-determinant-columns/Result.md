# A sharp three-ray bound and a determinant sampling theorem

**Exact theorem.** For three complex unit vectors $v_i$ in dimension three put
\[
 S=\sum_{i<j}|\langle v_i,v_j\rangle|^2,\qquad
 m=\max_{U\ {\rm unitary}}\min_i |\langle Ue_i,v_i\rangle|.
\]
For $0\le d\le 1/3$ set
\[
 B(d)=\min\left\{4d(1-d),\
           3\left(\sqrt{2d(1-d)}-d/2\right)^2\right\}.
\]
Then
\[
                S\le B(d)\quad\Longrightarrow\quad m^2\ge 1-d. \tag{1}
\]
For $d<1/3$ this is the largest possible threshold on $S$ alone. The bound is attained also at $d=1/3$.

**N22 consequence.** Suppose a finite collection of rank-one qutrit projections satisfies $\sum p_iP_i=I/3$ with $p_i\ge0$. Write $\nu=\sum p_i p_j\operatorname{tr}(P_iP_j)^2-1/6$ and $s_i=\operatorname{tr}A_i$ for $A_i\succeq0,\ A_iP_i=0$. At $V=79313/100000>v_H$ the labelled basis inequality
\[
          \sum_b\operatorname{tr}(A_{i_b}R_b)
               \le \frac{20687}{300000}\sum_b s_{i_b}                 \tag{2}
\]
holds with **three distinct labels of positive weight** if
\[
                 \boxed{\quad \nu\ \ge\ \frac{11096851969}{101250000000}.\quad} \tag{3}
\]
In particular $\nu\ge 0.1096$ suffices. Neither the number of labels nor the cost spectra are restricted. The proof gives the separate bound in (2) for each column. Only the local threshold (1) is claimed sharp. This does not settle the full [qutrit Hesse problem](../qutrit-three-quarters/Result.md).

## Determinant sampling

Draw the three labels independently from $p$. Let $D$ be the determinant of their unit Gram matrix. Given the first pair with squared overlap $x$, the expected value of $D$ is $(1-x)/3$ by the area of that pair and resolution on its orthogonal complement. The formula includes parallel pairs. Hence
\[
 {\bf E}D=2/9,\qquad {\bf E}(DS)=3{\bf E}(Dx)=1/6-\nu.
\]
There is a positive-probability triple with $D>0$ and $S\le(9/2)(1/6-\nu)$. If $\lambda_{\max}(A_i)\le c s_i$ for every positive-weight label with $1/2\le c\le1$, set $d=20687/(300000c)$. In this range the first branch of $B$ is smaller since $18d<4(1-d)$. Thus (1) and $A_i\preceq c s_i(I-P_i)$ imply (2) whenever
\[
                 \nu\ge 1/6-(8/9)d(1-d).                            \tag{4}
\]
Putting $c=1$ gives (3). The comparison with $v_H=(1+4\cos(\pi/9))/6$ follows from $(3+6V)(6V-3)^2>24$ and monotonicity above $1/2$.

## Reduction to a weighted polar factor

Write $L=[v_1,v_2,v_3]$. First suppose $L$ is invertible. As in the [simultaneous column proof](../qutrit-uniform-columns/Result.md), $m$ equals the minimum of $\|L\operatorname{diag}(a)\|_*$ over $a_i\ge0,\ \sum_i a_i=1$, where the norm is the sum of singular values. Indeed, the variational trace formula with column phases gives the upper bound on $m$. Minimize instead with $a_i\ge\epsilon$ for $0<\epsilon<1/3$. For the unitary polar factor $U$ the derivatives of the norm are the real diagonal entries of $U^*L$. This follows by maximizing a linear form over unitaries with a unique maximizer. The derivatives equal some $\mu$ on the free coordinates and are at least $\mu$ elsewhere. Their weighted mean is the norm, which is at most $\mu+3\epsilon$ since each derivative is at most one. These bases give the other inequality in the limit.

It suffices to show $S\ge B(d)$ whenever $m=\sqrt{1-d}$ for invertible $L$ and $0<d\le1/3$. Indeed, if $m<\sqrt{1-d}$, interpolate the Gram matrix from $I$ to $L^*L$ with parameter $h$. Use its positive square root as column matrix. The maximum over bases is continuous by compactness, including at a singular endpoint. Equality is reached for some $0<h<1$ where the new overlap sum $h^2S$ is strictly less than $B(d)$ if $S\le B(d)$. At $d=0$ the vectors are orthogonal.

Write $q=\sqrt{1-d}$. A single minimizing coordinate would give one. For a minimum on an edge, squaring the norm gives $a_i^2+a_j^2+2a_i a_j\sqrt{1-x}$, minimized at equal weights for pair overlap $x$. Then $x=4d(1-d)$.

At an interior minimum the Hermitian matrix $H=U^*L\operatorname{diag}(a)$ has diagonal $qa_i$. Its off-diagonal squared column norms are $d a_i^2$. Normalize the three squared magnitudes $|H_{jk}|^2$ opposite the respective indices $i$ to numbers $w_i$ of sum one. Set $u_i=\sqrt{1-w_i}$. Then $a_i$ is proportional to $u_i$, and the off-diagonal absolute entries of $U^*L$ are $\sqrt d\,g_{ij}$ with $g_{ij}=\sqrt{w_k}/u_j$ for distinct $i,j,k$. Every $u_i$ is positive. We may assume all $w_i>0$ by continuity in the following scalar bounds.

## The interior estimate

Define
\[
 P=\prod_i\frac{w_i}{u_i^2},\qquad
 c_i=\frac{w_i}{u_j u_k},\quad C=\sum_i c_i,\qquad
 Z=\sqrt P\sum_{i\ne j}\frac{u_i}{u_j},\qquad t=\sqrt{\frac{d}{1-d}} .
\]
Hermitian symmetry gives identical phases for the two terms in each inner product involving $q$. Bounding the remaining cross term from below by minus its magnitude gives
\[
 \frac{S}{d(1-d)}
    \ge\sum_{i<j}(g_{ij}+g_{ji}-t g_{ki}g_{kj})^2
    =3+2C-2tZ+t^2(1-2P).                                         \tag{5}
\]
Here $k$ is the unused index. The constant follows by summing the three squared column norms of $g$ with zero diagonal. Each of the six cross products is $\sqrt P\,u_k/u_j$ up to permutation. The last coefficient is $\sum_{i<j}w_i w_j/(u_i u_j)^2=1-2P$ by expansion.

We need the two bounds
\[
             C\ge1+\sqrt{2P},\qquad Z\le1+(6-2\sqrt2)\sqrt P .         \tag{6}
\]
For the first, $C\ge\sum w_i=1$, $\sum c_i^2=1-2P$, and $\prod c_i=P$. Therefore $(C-1)^2=2\prod(1-c_i)$. The inequality
$u_j u_k=\sqrt{(w_i+w_k)(w_i+w_j)}\ge w_i+\sqrt{w_jw_k}$
gives $\prod(1-c_i)\ge P$.

For the second, order the $u_i$ and put $x=\min u_i/\max u_i$. In logarithmic coordinates the sum of the two differences from the middle value to the endpoints is $-\log x$. Convexity of $\cosh z-1$ on $z\ge0$ and its zero value at zero give
\[
  \sum_{i\ne j}u_i/u_j-6\ \le\ 2(1-x)^2/x.
\]
It remains to show
\[
             1/\sqrt P\ge 2\sqrt2+2(1-x)^2/x .                     \tag{7}
\]
Normalize the squared $u_i$ by their largest value to $r=x^2,1-e,1$. Then $0\le e<r$ and
\[
 8P=\frac{(2-r-e)(r^2-e^2)}{r(1-e)}\le2r .
\]
Thus (7) holds for $x\le7/12$ since $x\le2-\sqrt2$. For the rest,
\[
 1-8P=(1-r)^2+e^2/r+e(1-r)\frac{e/r-r}{1-e}
          \ \ge\ (1-r)^2+e^2-e(1-r)\ge\tfrac34(1-r)^2.
\]
Here $e/r-r\ge e-1$. Consequently (7) follows by squaring if
\[
  3(1+x)^2\big(x+(1-x)^2/\sqrt2\big)^2
            \ge 4\big(\sqrt2 x+(1-x)^2/2\big).
\]
Replacing $1/\sqrt2$ by $7/10$ on the left and $\sqrt2$ by $17/12$ on the right, the difference has strictly positive coefficients in powers of $x-7/12$. The [rational expansion](criterion.log) gives all seven.

Since $\prod_i u_i^2=\prod_i(w_j+w_k)\ge8\prod_i w_i$, we have $0\le\sqrt P\le1/\sqrt8$. Substitution of (6) in (5) gives a concave quadratic in $\sqrt P$. Its endpoint values are
\[
      5-2t+t^2=4+(1-t)^2,\qquad 6-3\sqrt2\,t+3t^2/4.
\]
Multiplication by $d(1-d)$ proves (1).

## Sharpness

For the first branch use a pair of squared overlap $4d(1-d)$ and its common orthogonal direction. The equal-weight pair test gives $m\le q$ and the symmetric pair polar basis attains $q$. For the second, take $L$ with diagonal $q$ and all off-diagonal entries $-\sqrt{d/2}$. Its columns have norm one and its eigenvalues $q-\sqrt{2d},q+\sqrt{d/2},q+\sqrt{d/2}$ are nonnegative. The identity basis gives $m\ge q$ and the equal-weight trace norm gives $m\le q$. Its three squared overlaps give exactly the second branch. For $d<1/3$ a small increase of $d$ in the attaining family violates the desired amplitude with $S$ arbitrarily close to $B(d)$.

## Checks and floating search

The proof above is analytic. [criterion.py](criterion.py) uses fractions for the shifted polynomial, the visibility comparison and (4). It also checks the identities on 453 rational acute triangles. The finite cross-checks are supplementary.

~~~sh
python3 -IS criterion.py
~~~

**Floating only.** A separate [polynomial fit](any.log) adapted the [column model](../qutrit-column-trade/Result.md) to maximize the defect with the collision coefficient fixed at zero. Its sampled value $0.10959854$ did not improve (3). It gives no upper bound for the physical problem. Optional discovery uses NumPy, CVXPY and Clarabel.

~~~sh
SAVE=any OFFSET=1 python contact.py .896565
~~~

The separate [floating polar check](polar_test.log) constructs the column matrices directly. It compares the expansion in (5) with their Gram matrices on 5,000 inputs and checks both sharp families at 101 parameters. Run `python polar_test.py` with NumPy.
