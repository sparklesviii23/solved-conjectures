# Fourier uniformity of a carry distribution at the newest bit

Use the [fiber notation and subexponential bounds](fibers.md). On $G_t=\mathbb Z/2^t$ define, for $t\ge1$,
$$
 f_{t,c}(y)=a_t(c,y)-a_{t-1}(c,y\bmod 2^{t-1}).
$$
All expectations are uniform and all logarithms binary. Define $\|f\|_{U^3}^8$ to be the mean over $x,h_1,h_2,h_3\in G_t$ of
$$
 \prod_{\omega\in\{0,1\}^3} \mathcal C^{|\omega|} f(x+\omega\cdot h),
$$
where $\mathcal C$ means complex conjugation. This is nonnegative by averaging the last direction first, giving a mean of squares of absolute values.

**Theorem.** There is $\alpha>0$ such that
$$
 \mathbb E_c\|f_{t,c}\|_{U^3}\ll 2^{-\alpha t}. \tag{1}
$$
This allows control of three correlated carry distributions under a randomly chosen offset. All arguments below concern finite groups. No inverse theorem on Gowers norms is required.

## 1. The Fourier weights

Write $e(z)=\exp(2\pi i z)$ and $\widehat a(b)=\mathbb E_y a_t(c,y)e(-by/2^t)$. By independent binary choices in the input, with $u=c-t$,
$$
 w_t(b):=|\widehat a(b)|^2
  =\prod_{j=1}^t \cos^2\big(\pi(u+j)b/2^j\big). \tag{2}
$$
The Fourier coefficients of $f_{t,c}$ are those of $a_t$ at odd $b$, and zero at even $b$. Indeed the average of $a_t$ on the two lifts of a lower residue is $a_{t-1}$. Parseval gives $\sum_b w_t(b)=M_2(t,c)\le U_2(t)=2^{o(t)}$.

We also have
$$
 \mathbb E_c\sum_{b\text{ odd}} w_t(b)^2\le (3/4)^{t-1}. \tag{3}
$$
For odd $b$ the frequency pair $(b,-bc)$ is distinct for each choice of $b,c$ modulo $2^t$. Summing fourth powers over all frequency pairs for the graph $(D(x),x)$ gives by orthogonality the number of ordered additive quadruples of the graph divided by $2^{2t}$. A further division by $2^t$ averages over $c$.

To count quadruples, put $d_i$ equal to the difference of the two bit sums at position $i$. The relations are $\sum d_i2^i\equiv\sum i d_i2^i\equiv0\pmod {2^t}$. If the first nonzero difference occurs at $i<t-1$, then $d_i=\pm2$ and $d_{i+1}$ is odd by the first congruence. Subtracting $i$ times the first congruence from the second contradicts this modulo $2^{i+2}$. Thus there are 6 choices at each of the first $t-1$ bits and 8 at the last, proving (3).

Fix a small $\kappa>0$ such that $2^{2\kappa}(3/4)<1$. Except on an exponentially small fraction of offsets,
$$
 \max_{b\text{ odd}} w_t(b)\le2^{-\kappa t}. \tag{4}
$$
This follows by (3). The exceptional set is harmless in (1), since $\|f_{t,c}\|_\infty\le2^{o(t)}$ by the fiber bound.

## 2. Two descriptions of a Fourier cube

Expand the cube average using Fourier series. The eight frequencies $b_\omega$ must satisfy the four equations
$$
 \sum_\omega(-1)^{|\omega|} b_\omega=0,\qquad
 \sum_\omega(-1)^{|\omega|}\omega_i b_\omega=0\quad (i=1,2,3).
$$
These are exactly the affine cubes $b_\omega=b_0+\sum_i\omega_i h_i$. The equations give vanishing mixed second differences on the faces with a fixed coordinate, by using a coordinate equation or its difference from the first equation. Put
$$
 X=(b_{000},b_{100},b_{010},b_{001})=(x_0,x_1,x_2,x_3),\qquad
 Y=(b_{110},b_{101},b_{011},b_{111}).
$$
Then
$$
 Y=(x_1+x_2-x_0,\ x_1+x_3-x_0,\ x_2+x_3-x_0,\ x_1+x_2+x_3-2x_0). \tag{5}
$$
The map is invertible over the integers, as the opposite vertex and its three neighbors determine the cube by the same rule with vertices relabeled. In particular either list of low bits determines the other list of low bits at every depth.

By absolute values the eighth power of the norm is bounded by
$$
 W=\sum_{\text{affine cubes with all entries odd}}
   \prod_\omega w_t(b_\omega)^{1/2}. \tag{6}
$$
We prove $W\le2^{-\delta t}$ for some $\delta>0$ whenever (4) holds and $t$ is sufficiently large. Suppose otherwise along a sequence with $\log W\ge-o(t)$ and $t\to\infty$. Use as a probability law on cubes the indicated weights divided by $W$. Write $H$ for entropy in bits, $H_*$ for the entropy of the whole cube, and
$$
 C_*=\tfrac12\sum_\omega\mathbb E[-\log w_t(b_\omega)].
$$
The expectation is now with respect to the cube law. From the definition,
$$
 H_*=C_*+\log W\ge C_*-o(t),\qquad C_*\ge 4\kappa t. \tag{7}
$$
Subadditivity of entropy on each of $X,Y$ and the elementary entropy bound against the weights $w_t$ give
$$
 H_*\le\tfrac12\sum_\omega H(b_\omega)
 \le C_*+4\log U_2(t)=C_*+o(t). \tag{8}
$$
For the latter bound normalize the weights to a probability distribution and apply nonnegativity of relative entropy, or Jensen's inequality for the logarithm. It follows that the sum of the two nonnegative differences $\sum H(X_i)-H(X)$ and $\sum H(Y_i)-H(Y)$ is $o(t)$.

## 3. Entropy in blocks of Fourier digits

Fix a positive integer $B$. Read all eight frequencies in successive **low to high** blocks of $B$ bits, with a possible final shorter block. In each full block condition on all previous bits. Under this conditioning the two lists of current digits are related by (5) modulo $2^B$ followed by a fixed translation, accounting for the carries from lower bits. Each list has a probability distribution on $(\mathbb Z/2^B)^4$.

For either list the expected sum over blocks of the differences between the sum of the four marginal entropies and the joint entropy is $o(t)$. Indeed by the chain rule the joint entropies sum in expectation to $H_*$. Conditioning on all previous bits can only decrease each marginal entropy compared with conditioning on that coordinate's previous bits alone. Thus the differences are bounded in sum by those in Section 2. All differences are nonnegative.

Here is the equality case at one block. If both lists have independent coordinates under their conditional law, then their coordinates are uniform on cosets of a common subgroup of $\mathbb Z/2^B$. To prove it, any one output containing an input with coefficient $\pm1$ has entropy at least that input's entropy. Use independence and condition on all other inputs. Each of the first three outputs contains $x_0$ and two of $x_1,x_2,x_3$ with unit coefficients. The last contains all three of $x_1,x_2,x_3$ with unit coefficients. For instance match the inputs $x_0,x_1,x_2,x_3$ to the first, second, third, fourth outputs respectively. The total entropies on both sides agree by independence and invertibility. Thus every matched inequality is an equality. The other inequalities force all four entropies equal. In detail the first output gives $H(x_0)\ge H(x_1),H(x_2)$, the second $H(x_1)\ge H(x_0),H(x_3)$, the third $H(x_2)\ge H(x_0)$ and the fourth $H(x_3)\ge H(x_1)$.

Equality of entropy for a sum of independent variables and one unit-coefficient summand implies that its law is unchanged by translations by differences in the support of any other unit-coefficient summand. This follows by strict concavity of entropy applied to a mixture of translates of the first law. Any two inputs occur with unit coefficients in one of the first three outputs. Hence each input law is invariant under the subgroup generated by differences in each other input's support. These subgroups are therefore identical, and each law is uniform on a coset. The output laws are uniform on cosets of that subgroup as well, by (5).

For fixed $B$, it follows that outside a proportion tending to zero of the full blocks and their conditioning events, the eight marginal distributions are arbitrarily close to such coset laws. More precisely, for any fixed tolerance the probability of exceeding it for a uniformly chosen full block and its random conditioning data tends to zero. This uses compactness of the probability simplex, continuity of entropy and the finite list of translations in (5). Otherwise a limit law would have both entropy differences zero while staying away from the equality cases.

## 4. Cosets have either low entropy or high cost

Take $K$ an absolute constant large enough and use the bounded continuous truncated cost
$$
 g(z)=\min(K,-\log\cos^2(\pi z)),
$$
with value $K$ at a zero of the cosine. Choose $K$ so that the mean of $g$ on the circle exceeds $3/2$. This is possible since the untruncated mean is 2. For example $\int_0^1\log_2|\cos(\pi z)|\,dz=-1$ follows by doubling the variable in the integral of $\log |\sin|$ and using $\sin(2x)=2\sin x\cos x$. By uniform continuity, for a fixed sufficiently large $D_0$ the mean on any translate of the equally spaced grid of $2^d$ points, $d\ge D_0$, is at least $3/2$.

Consider one coordinate at a block beginning after $l$ low bits. A uniform coset law on $\mathbb Z/2^B$ has $f$ fixed low bits and $B-f$ fair higher bits. For $a>f$, the argument of $g$ in (2) at $j=l+a$ ranges uniformly over a translated grid of size
$$
 2^{\max(0,\ a-f-\nu_2(u+l+a))}.
$$
Use $\nu_2(0)=+\infty$. Among the free bits only $O(1+\log B)$ can have grid exponent below $D_0$. Indeed discard the first $D_0+\lceil\log_2 B\rceil+1$ free bits. Failure for any later one requires divisibility of $u+l+a$ by a power of two greater than $B$, which occurs at most once in the block. The expected truncated block cost is therefore at least
$$
 \tfrac32 H(\text{coordinate block})-O(1+\log B)
$$
under a coset law, uniformly in the offset and all past bits.

The costs are bounded by $KB$, so for fixed $B$ the same inequality holds after averaging the conditional laws of Section 3, with error $o(1)$ per full block as $t\to\infty$. This follows first for an arbitrary tolerance by convergence to the coset laws, and then by letting the tolerance tend to zero. Summing over blocks and all eight coordinates with weight $1/2$ gives
$$
 C_*\ge\tfrac32 H_*-O\left(\frac{t(1+\log B)}B+B\right)-o_B(t).
$$
Here the sum of the conditional marginal entropies dominates the joint entropy on each list, and a short final block costs at most $4B$ bits of joint entropy. The notation $o_B(t)$ uses $B$ fixed.

Use (7) to conclude $H_*/2\le O(t(1+\log B)/B+B)+o_B(t)$. This contradicts $H_*\ge4\kappa t-o(t)$ by choosing $B$ sufficiently large and then sending $t$ to infinity. Thus (6) is exponentially small under (4), proving (1).

This estimate averages over all offsets modulo $2^t$. It is not a statement of randomness along the strict orbit of any given integer.
