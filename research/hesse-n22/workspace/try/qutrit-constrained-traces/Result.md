# Three quarters for arbitrary contact weights and trace ratio at most 8/5

**Exact computer-assisted theorem.** Let \(3\le n\le9\), let \(P_i\) be rank-one projectors on complex three-space, and assume \(\sum p_iP_i=I/3\) with positive probabilities. Let \(A_i\succeq0\), \(A_iP_i=0\), and \(s_i=\operatorname{tr}A_i\). If
\[
 \max_i s_i\le (8/5)\min_i s_i,
\]
there is an orthonormal basis with projectors \(R_a\) and labels \(j_a\), with repeats allowed, such that
\[
 \sum_a\big(s_{j_a}/12-\operatorname{tr}(A_{j_a}R_a)\big)\ge0.
\]
There is no balance requirement on the weights and no restriction on the two eigenvalues within each complementary plane. Thus a strict separating witness for unrestricted 3/4 would have to have trace ratio greater than 8/5 on the chosen active contacts. This is a restriction on the dual costs. The [unrestricted 29/40 result](../qutrit-joint-envelope/Result.md) is unchanged by this theorem.

## Replay

From this directory, keeping the sibling qutrit-projected-sos and qutrit-tilted-bands sources in place, run with Python 3.13 or a compatible interpreter.

~~~sh
D="$PWD"
cd "$(mktemp -d)"
python3 -IS "$D/proof.py"
python3 -IS "$D/audit.py" r16.gz
~~~

[Integer certificate](r16.gz) · [checker](proof.py) · [replay](replay.log) · [independent tests](audit.log). Only integers and rational numbers are used for acceptance. The displayed decimal is informational. The proof uses a mathematical reduction and finite checks, without a proof-assistant formalization.

## 1. Assumptions under strict loss

If any trace is zero, assign that label everywhere. Otherwise scale so that \(1\le s_i\le R=8/5\). Suppose every labelled basis has strictly negative score. Use the [binary argument](../qutrit-tilted-bands/Result.md) with \(\alpha=1/12\). For a distinct pair write
\[
 (X,Y)=(P_i,P_j),\quad (p,q)=(p_i,p_j),\quad (s,t)=(s_i,s_j),
 \quad x=\operatorname{tr}(XY),\quad y=\operatorname{tr}(A_iY)/s,\quad z=\operatorname{tr}(A_jX)/t.
\]
We have \(p,q\le1/3\) and \(9pqx\le(1-3p)(1-3q)\) by the two-column Gram bound. Put
\[
 c=(10-1/R)/12,\quad j_*=(10R-1)/12,\quad d=c^2/(c+j_*).
\]
Then both y and z lie between zero and \(\min(1-x,c-dx)\). Indeed the binary differences satisfy
\(-J I\prec A_i-A_j\prec K I\), with \(K=(10s-t)/12\), \(J=(10t-s)/12\). For \(x<1\) the variance of this difference at the ray Y is at least \(xs^2y^2/(1-x)\), by support of \(A_i\), and at most \((K-sy)(J+sy)\). The upper root for sy is concave in \(1-x\) and its tangent at one is \(K-K^2x/(K+J)\). This expression increases with K and J. Divide by s and bound the two ratios by c and \(j_*\). Support gives the other bound and handles \(x=1\). Exchange the labels for z.

## 2. A local inequality for distinct triples

Use the [projected Gram construction](../qutrit-projected-sos/Result.md). Here are the precise polynomial and correction used in this experiment. For an ordered triple X,Y,Z set \(L=Z-I/3\), \(r=2x-1\), and \(H(B)=(B+B^*)/2\). Write
\[
 l=(\operatorname{tr}(XL),\operatorname{tr}(YL),\operatorname{Re}\operatorname{tr}(XYL)).
\]
Concatenate the nine operators \((I l,Y l,L,H(YL),H(YXL))\) multiplied by \(r^k\) for \(k=0,1,2\), followed by \(r^k(I,Y)\) for \(k=0,1,2,3\). Use the 35 integers in t as their coefficients. Write f for this ordered term and \(F_X=f(X,Y,Z)+f(X,Z,Y)\). All scalar scores below are in integer certificate units. The verifier's ordered polynomial is six times the stated term after compression to \(Q=I-X\), since \(QH(YX)Q=0\).

The integer Gram arrays generate \(T_X,B_{XY},S_X\) and a nonnegative scalar \(Z_{XY}\) multiplying I. T and S include the Y,Z swap. The scalar uses the same scalar monomial Gram blocks with phase charge of 1-norm at most two and nonnegative factors 1, pair overlap complements or the Gram determinant. Positivity is checked by fraction-free elimination. Operator generators are scalar multiples of I, columns or conjugate cross products as detailed in the linked proof. For degree ten the monomial total degrees during these operations are at most twelve, below the packed exponent base 16. The checker cancels \(\det(G)I=V\operatorname{adj}(G)V^*\) with columns V and Gram matrix G, then bounds operator norms by sums of absolute coefficients. This identity remains valid at singular triples. Compression permits discarding the X row and column of outer products.

Let U be the sum of the three T operators. Define
\[
 D_X=(2\operatorname{tr}U-3\operatorname{tr}T_X)I-3U,
 \qquad \|D_X\|\le9h.
\]
The same bound works cyclically. Set \(T'_X=T_X+D_X/9+hI\). Each increment lies between 0 and \(2hI\). The corrected matrices all have trace \(\operatorname{tr}U/3+3h\) and sum to this multiple of I. They form a nonnegative mixture of labelled bases. To see this, normalize to trace one if the factor is positive. At an extreme point at least one effect must be rank one, since otherwise the spaces of supported traceless perturbations have total real dimension at least nine and the sum constraint has dimension eight. That effect is a projector, with the two remaining effects complementary on its plane and hence jointly diagonalizable. Zero factor contributes zero.

Write \(\mathrm{Sym}\) for adding the Y,Z swap and W for \(B_{YX}\). The combined loss before correction is
\[
 C_X=T_X-\operatorname{tr}(T_X)I/12+
 \mathrm{Sym}\big(W-B_{XY}+(10\operatorname{tr}B_{XY}-\operatorname{tr}W)I/12\big).
\]
This uses the eigenvectors of \(B_{XY}\) as singleton columns assigned Y, with the plane assigned X. Add the positive slack S and the ratio term
\[
 J_X=\mathrm{Sym}(Z_{XY}-Z_{YX}/R) I.
\]
The latter has nonnegative total contraction since every ordered contribution is \(Z_{XY}(s_i-s_j/R)\). Put \(V_X=C_X+S_X+J_X+F_X\). The checker bounds
\[
 e=\min\left(2h+\|QV_XQ\|_{\rm bd},
 \tfrac34 h+\|Q(V_X+(D_X-\operatorname{tr}(D_X)I/12)/9)Q\|_{\rm bd}\right).
\]
The first bound uses the increment estimate, the second includes the signed correction before taking the norm. The loss of the corrected tests is nonnegative by the strict-loss assumption. Hence for each unordered triple
\[
 \sum_{i\text{ in triple}}\operatorname{tr}(A_iF_{P_i})\le e\sum_{i\text{ in triple}}s_i .
\]

## 3. Summing and controlling the error

Multiply by \(3p_i p_j p_k\) and sum unordered triples. The total on the right is at most
\[
 \tfrac32 eR\sum_i p_i\left((1-p_i)^2-\sum_{j\ne i}p_j^2\right)
 \le \tfrac32 eR\tfrac78\left(\tfrac89\right)^2=\tfrac{28}{27}Re.
\]
Indeed at most eight terms occur in the inner sum of squares. Also \(u(1-u)^2\) is concave on \([0,1/3]\), so Jensen after padding to nine weights with zeros gives the second factor.

For the left side sum over the third label. L becomes \(uI-pX-qY\), \(u=(p+q)/3\). Thus the first nine entries after contraction with \(A_i/s\) are
\[
 (l',yl',u-qy,(u-q)y,-qxy),\quad
 l'=(u-p-qx,u-px-q,-2ux).
\]
Keep their powers of r. The last eight entries are now \((1-p-q)r^k(1,y)\). Let G be the contraction with t. The full left side is
\[
 3\sum_{i<j}pq\,[sG(p,q,x,y)+tG(q,p,x,z)],
\]
where in this display the scalar t preceding G is the trace of the second cost.

## 4. Continuous pair and row tests

At \(p=i/(3N)\), \(0\le i\le N\), and \(s=1,R\), the table supplies integers A,B,C. Interpolate linearly in each variable. It certifies
\[
 sG(p,q,x,y)+tG(q,p,x,z)\ge A(p,s)+xB(p,s)+yC(p,s)+A(q,t)+xB(q,t)+zC(q,t).
\]
Both sides are affine separately in each of p,q,s,t, for fixed x,y,z. At a grid node the allowed x range uses the **lowest** weights in incident cells. Thus this test covers every cell interpolating from the node. For each of the two affine pieces of the common upper bound on y,z, substitute either endpoint independently. What remains is a polynomial of degree at most four in x. Check nonnegative Bernstein coefficients on the entire admissible interval, recursively bisecting if needed.

Summing against q for the other labels uses the moments \((1-p,1/3-p,1/3)\) for \((1,x,y)\). The row test is
\[
 p[3A(1-p)+(1-3p)B+C-\delta]-\mu(1-9p)\ge0,\qquad\mu\le0 .
\]
It is affine in s and cubic at most in p on each cell, checked by the same Bernstein method. Summing yields the lower bound \(\delta+\mu(n-9)\ge\delta\). The exact inequality \(\delta-(28/27)Re>0\) contradicts Section 3 and proves the theorem.

## Floating-point search

Proposal generation used Clarabel and HiGHS. Some proposals incurred numerical errors and uncorrected rounding failed. Alternating projections on the coefficient equations and positive cones, followed by refitting the row table and charging the exact residual, produced the verified data. From this directory use NumPy, SciPy, highspy and Clarabel.

~~~sh
export PYTHONPATH=../qutrit-trace-sos:../qutrit-cost-colors:../qutrit-distinct-triples:../qutrit-weighted-triples:../qutrit-projected-sos:../qutrit-tilted-bands
SAVE=proposal python uniform.py 10 12 1.6 4 25
python alternating.py proposal.npz corrected 800
python pack.py corrected.npz trial.gz
~~~

[Search](u16.log) · [correction](fix16.log). Solver versions and numerical trajectories can change the proposals. Only the archived integer data and exact replay are used for the proof.
