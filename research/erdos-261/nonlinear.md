# Nonlinear Frobenius models for the Erdős 261 recurrence

**Research draft.** This is an obstruction, not a proof of termination. In particular it leaves open methods which work only on a thin set of primes or use a family of growing complexity.

## Statement

Fix one integer orbit
$$
 0<R_k<k+2,\qquad R_{k+1}=2R_k-(k+1)b_{k+1},\quad b_{k+1}\in\{0,1\}
$$
starting at any fixed index. Let $P\in\mathbb Z[X]$ be nonconstant with positive leading coefficient. Let $G$ be the compact simultaneous image of the absolute Galois group of the rationals under the 2-adic cyclotomic character $\chi$ and finitely many continuous matrix representations over a finite extension $E/\mathbb Q_2$, unramified outside finitely many primes. Write $g_p$ for arithmetic Frobenius, so $\chi(g_p)=p$.

Let $B(g,Y)$ be a polynomial of bounded degree in $Y$ whose coefficients are conjugacy invariant on $G$ and locally given by convergent power series over $E$ in the matrix entries and cyclotomic coordinate. Then the primes satisfying
$$
 B(g_p,Y)\not\equiv0,\qquad B(g_p,R_{P(p)})=0
 \tag{1}
$$
have **relative natural density zero among the primes**. In fact their Frobenius limit set has Haar measure zero in $G$.

This covers a fixed nonlinear analytic function, quotients wherever the denominator is nonzero after clearing it, algebraic choices of roots, and a finite menu of such rules. It covers $P(p)=p+1$, an even candidate ending index, as well as $P(p)=p$. Neither a different choice of root at each prime nor a polynomial transformation of the index evades this obstruction. The conclusion is about reproducing the actual remainders. A test of a property of the remainders is a different question.

## 1. Analytic curves on a positive-measure set

Use the [closed carry relation and its proof of tangency](langlands.md), with
$$
 C=\{(H,D(q)-Hq): H,q\in\mathbb Z_2\},\qquad
 D(q)=\sum_{j\ge0} j2^j e_j(q)
$$
where $e_j$ are the binary digits from low to high. Every limit of $(k,R_k)$ as ordinary indices tend to infinity lies in $C$.

We need a strengthened curve lemma. Suppose $H(t),F(t)$ are restricted power series on $\mathbb Z_2$, $H$ is 1-Lipschitz into $\mathbb Z_2$, and $F$ takes values in $E$. Suppose $(H(t),F(t))\in C$ on a measurable set $S$ of positive measure. We use two cases:

* If $H$ is constant, $F$ is constant.
* If $H'$ never vanishes, then on the entire parameter ball $F=a+bH$, where $-b\in\mathbb Z_2$ and $a=D(-b)$.

First the values of $F$ on $S$ belong to $\mathbb Q_2$. Taking coordinates in a basis of $E$ containing 1, every other component is identically zero by the one-variable identity principle. This principle follows by expanding at an accumulation point and taking the first nonzero term. Translation preserves a restricted series on the unit ball.

For almost every $t\in S$ there is a simultaneous witness
$$
 F(t)+H(t)q=D(q),\qquad F'(t)+H'(t)q=0. \tag{2}
$$
Indeed, the counting proof of tangency in Section 2 of [langlands.md](langlands.md) is local. At a point with no such witness take the same small ball $U$ on which the valuations of the derivatives for actual witnesses are bounded by $E_0$. Use only witnesses at parameters in $U\cap S$. The flipped classes are still disjoint between groups, and each covered parameter class still requires $2^s$ flipped residues. The resulting bound is $\mu(U\cap S)\le2^{E_0-s}$ for arbitrarily large $s$. This argument never uses nonvanishing of $H'$ separately. A countable cover proves (2) almost everywhere.

When $H$ is constant, $F'$ vanishes on a positive-measure set, proving the first case. Otherwise put $q(t)=-F'(t)/H'(t)$. If its derivative is not identically zero, choose a density point $t$ of the simultaneous-witness set with $q'(t)\ne0$ and with (2) holding. The exceptional derivative zeros are null by clearing the denominator and using the identity principle. Density points exist by the ordinary differentiation theorem on nested binary cylinders, equivalently dyadic differentiation on $[0,1]$ after identifying the low bits with successive fractional digits. For every sufficiently large $r$ the annulus $v_2(t'-t)=r$ contains another such witness point $t'$, since this annulus occupies half its parent ball.

Now $m=v_2(q(t')-q(t))=r+v_2(q'(t))$. Choose $r$ making $m$ opposite in parity to $H(t)$. The first differing bit gives
$$
 v_2(D(q(t'))-D(q(t))-H(t)(q(t')-q(t)))=m.
$$
But (2) and Taylor expansion give valuation at least $2r-O(1)$ as the linear term cancels. This contradiction proves $q'$ identically zero. Constancy on a small ball and the identity principle for $F'+qH'$ give a single constant $q$ on the whole parameter ball. Equation (2) yields the asserted affine formula.

## 2. Passing from one-parameter curves to open sets

Write $H(g)=P(\chi(g))$. Work on a small open coset $V=g_0U$ in $G$, with $U$ a compact open subgroup congruent to the identity modulo 4 in all coordinates. Shrink $U$ so that a given analytic function $F$ on $V$ is represented by one convergent chart there. For $w\in U$ the maps $t\mapsto gw^t$ are defined on $\mathbb Z_2$ by the matrix binomial series and remain in $V$ by continuity. They give restricted series for $F(gw^t)$ after shrinking the chart if needed. The binomial coefficient bound in [langlands.md](langlands.md) gives uniform convergence in series norm, and $H(gw^t)$ is 1-Lipschitz.

For any measurable subset $A\subset V$ of positive Haar measure, and any fixed $w\in U$, almost every $g\in A$ has a positive-measure set of $t$ with $gw^t\in A$. Indeed the function $I(g)=\int 1_A(gw^t)\,dt$ is constant along each such curve by translation invariance. Integrating $1_A$ over $\{I=0\}$ and averaging its translates gives zero. This argument works simultaneously for a countable family of $w$.

Two consequences follow.

1. For a locally analytic function on $G$, almost every point of its zero set is interior to that zero set. Take $A$ to be the zero set in a chart and use a countable dense subset of $U$. For almost every $g\in A$ the function vanishes identically along all these curves by the identity principle, hence throughout $gU$ by continuity.
2. Suppose $A$ is a positive-measure set with $(H(g),F(g))\in C$ on $A$. Exclude the finitely many critical values of the cyclotomic coordinate where $P'(\chi)=0$. These fibers have measure zero since $\chi(G)=\mathbb Z_2^\times$. Take a chart avoiding them. Then $F=a+bH$ on an open coset meeting $A$ in positive measure, with $a=D(-b)$.

For the second assertion, choose $w$ with $\chi(w)$ generating the open subgroup $\chi(U)\subset1+4\mathbb Z_2$ topologically. Such a generator exists by the 2-adic logarithm. Write $U_0=U\cap\ker\chi$. Each element of $U$ is $w^t v$ with $v\in U_0$. Take a countable dense set of $v$ in $U_0$. The constant-coordinate case of the curve lemma shows that for almost every $g\in A$, $F(gv)=F(g)$ for all $v\in U_0$. Call this full-measure subset $A'$. Apply the averaging observation again with $w$ and $A'$. At a suitable $g\in A'$, the varying-coordinate curve lemma gives $F(gw^t)=a+bH(gw^t)$ for every $t$ because the derivative of $P(\chi(g)\chi(w)^t)$ never vanishes there. For each fixed $v\in U_0$, the analytic difference $F(gw^t v)-F(gw^t)$ vanishes when $gw^t\in A'$, a set of positive measure. Hence it vanishes everywhere. This proves the affine formula on $gU$.

## 3. Allowing singular equations and nonunique roots

Let $Z$ be the set of limiting pairs $(g_p,R_{P(p)})$ along primes in (1) tending to infinity, allowing every conjugate of $g_p$. This is a compact subset of $G\times\mathbb Z_2$. It lies over the carry relation by Section 1. If its projection has measure zero, finite Chebotarev proves the claim. Indeed compact conjugacy-invariant sets can be covered by their images pulled back from finite quotients with measures decreasing to their own measure. All but finitely many matching primes lie in each such cover by compactness, and its relative prime density equals its Haar measure by [the finite Chebotarev theorem](https://www.math.mcgill.ca/~darmon/courses/19-20/algebra1/milne.pdf#page=148).

Suppose instead that the projection has positive measure. Outside a Haar-null set there are open charts on which the degree and the squarefree reduction of $B$ behave regularly. Here are details to handle collisions of roots. In the Euclidean algorithm for $B$ and its derivative in $Y$, test each candidate leading coefficient for zero. Almost everywhere, each test has locally constant outcome by consequence 1 above and continuity. Restrict to those open pieces, dividing only by nonzero analytic functions. There are finitely many degree drops and a countable basis of charts. The pieces on which $B$ vanishes as a polynomial cannot meet the projection since no matching prime lies there. A nonzero constant polynomial also cannot vanish on a limiting pair. On the remaining pieces divide by the monic gcd to obtain an analytic polynomial with precisely the same distinct roots, all simple, at every point of the piece.

At each remaining limiting pair the simple root gives an analytic branch $Y=F(g)$ on a smaller chart, unique in a neighborhood of that root. For completeness, if the reduced polynomial is $Q$ and its derivative at the pair is $d\ne0$, iterate $Y\mapsto Y-Q(g,Y)/d$. In coordinates centered at the pair, shrink the $Y$ ball and then the parameter ball so the constant displacement is within the $Y$ radius and the terms depending on $Y$ have Lipschitz constant strictly below one. This follows by the vanishing of the linear coefficient of the iteration at the center. The same coefficient bounds give contraction in the supremum norm of the coefficients of the rescaled convergent series, hence an analytic fixed point. The chart functions extend locally to the ambient matrix coordinates by their defining series.

Cover these pairs by countably many compact open rectangles of this kind. Some rectangle contains a portion of $Z$ projecting onto a positive-measure set $A$. Its root branch satisfies the hypothesis of consequence 2. Thus on a smaller open coset the branch equals $a+bH$ with $a=D(-b)$. This coset contains a projected limit point from the rectangle. Since the root is unique within its chosen neighborhood, infinitely many actual matching primes satisfy
$$
 R_{P(p)}=a+bP(p).
$$

Two distinct large indices show $a,b\in\mathbb Q$, and unbounded indices give $0\le b\le1$ by strictness. As in [the final slope argument](langlands.md), $b=0$ forces $a=0$, and $b=1$ forces $a=2$, both impossible. For $b=u/d$ in lowest terms with $0<u<d$, $d$ is odd because $-b\in\mathbb Z_2$. The integer values force $da\in\mathbb Z$, whereas $dD(-u/d)\notin\mathbb Z$ by [the periodic digit computation](endpoints.md). This contradiction proves the proposition.

## 4. A nonlinear cyclotomic test for the pattern itself

One can bypass the fixed-model restriction by changing the conductor. Here the abelian reciprocity data are elementary. Arithmetic Frobenius at an odd prime $p$ acts on the $2^m$-th roots of unity by raising to $p$, revealing $p\bmod 2^m$. Take $H=p+1$, an even candidate final exponent. For $s=H-n\ge m$ a true finite ending forces
$$
 H\bmod 2^m\in A_m=
 \{D(q)q^{-1}\bmod 2^m:0<q<2^m,\ q\ \text{odd}\}. \tag{3}
$$
This is a nonlinear function of the reversed suffix $q=\sum_{j=0}^{m-1}2^j b_{H-j}$, using absolute indices. The last digit is one. The test follows by unrolling the recurrence to get $0=2^m r_{H-m}-Hq+D(q)$.

At every fixed $m\ge1$ this accepts at least the class $p\equiv-1\pmod {2^m}$, using $q=1$. Hence it accepts a positive relative density of primes. Yet the set of primes allowing a true ending at $p+1$ has relative density zero, even when the start is allowed to vary. Here is why the order of the quantifiers matters:

* The sets $A_m$ as unions of 2-adic cylinders decrease with $m$. Their measures tend to zero by [the invisible-bit argument](endpoints.md), Section 3, with odd witnesses. For any prescribed number of invisible bits, take $m$ at least the largest of the finitely many moduli exponents used there and project its witnesses down.
* Any true end has $H\le2^{s+1}$, by summing the available weights. Thus for every fixed $m$ all sufficiently large ends pass (3). The fraction of odd prime classes passing is at most twice the cylinder measure, by finite cyclotomic Chebotarev. Let $m$ grow after taking the upper density.
* The same zero-density conclusion holds for $H=P(p)$ as in the proposition. The intersection of the cylinders has Haar measure zero, and so does its inverse image under $P$ on the odd units. Indeed away from the finitely many roots of $P'$, each point has a small ball on which $|P(x)-P(y)|_2=|P'(x_0)|_2 |x-y|_2$ by the polynomial divided difference. Such a map pulls back null sets to null sets by covering with balls. Use a countable cover and then finite cyclotomic Chebotarev on the decreasing inverse images.

Thus no nonempty fixed finite Frobenius conjugacy class can guarantee an ending at $P(p)$ for all sufficiently large primes in the class. This statement concerns sufficient tests for endings, even if they do not model remainders.

At full length $m=s$ one needs more than integrality: the quotient $(Hq-D(q))/2^s$ must equal **the specified start $n$**. With this equality and $0<q<2^s$ odd, the representation follows directly by expanding $q$ into bits. For $n\ge2$ it cannot consist of just one term. For example $n=4$, $p=7$, $H=8$, $m=3$ admit the suffix $q=1$ by (3). This requires $r_5=1$, whereas the only viable remainder at 5 from start 4 is 3. No other suffix works here either: at 6 the path can end or continue with 6, which gives 5 at 7 and 2 at 8. So 8 is a false positive for start 4.

There is also a complete exclusion for the nonlinear choice $H=p^2+1$ at odd primes. Directly $A_3=\{0,6\}$ modulo 8, whereas $p^2+1\equiv2\pmod8$. For $H\ge10$ the bound $H\le2^{s+1}$ ensures $s\ge3$.

The sparse prime set is not proved empty. The estimates here cannot force a member of it for each prescribed start. Restricting to polynomial prime indices was an attempted sufficient strategy, not an assumption of the original problem.
