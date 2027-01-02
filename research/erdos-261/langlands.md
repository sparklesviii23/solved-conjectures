# Testing a Frobenius-trace approach to Erdős 261(ii)

**Result and scope.** Fix an initial index $n$. Suppose integers $R_k$ for $k\ge n$ satisfy
$$
 0<R_k<k+2,\qquad R_{k+1}=2R_k-(k+1)b_{k+1},\quad b_{k+1}\in\{0,1\}.
$$
This includes the infinite [positive-residue orbit](contacts.md) for every start, as well as any hypothetical infinite greedy survivor.

**Proposition.** There do not exist finitely many continuous representations $\rho_i$ of the absolute Galois group of the rationals into $\mathrm{GL}_{d_i}(E)$, unramified outside finitely many primes, with $E$ a finite extension of $\mathbb Q_2$, and fixed rational numbers $c_i$, such that
$$
 R_p=\sum_i c_i\operatorname{tr}\rho_i(\mathrm{Frob}_p)
 \tag{1}
$$
for all but finitely many rational primes $p$. We use arithmetic Frobenius. Dual representations allow the other convention. In particular neither the signed coordinate $2R_p-p-2$ nor its quotient by $p$ has such a description, since constants and $p$ come from the trivial and cyclotomic representations, and products of traces come from tensor products.

This excludes one specific construction. It neither excludes arbitrary uses of automorphic forms nor implies termination. The proof uses the classical finite Chebotarev theorem, not any of the anonymous conjectural identifications.

## 1. The closed carry relation

Use $v=v_2$ with $v(2)=1$. On the 2-adic integers put
$$
 D(q)=\sum_{j\ge0} j2^j e_j(q),\qquad q=\sum_{j\ge0}2^j e_j(q),\quad e_j(q)\in\{0,1\}.
$$
This is continuous and 1-Lipschitz. Let $C$ be the set of pairs $(H,D(q)-Hq)$ for $H,q\in\mathbb Z_2$. It is compact. For each fixed $m$ and $k\ge n+m$, the last $m$ digits of the recurrence in reverse order give a witness $q$ such that
$$
 R_k\equiv D(q)-kq\pmod {2^m}.
$$
Consequently every 2-adic limit of $(k,R_k)$ along indices tending to infinity in the ordinary sense belongs to $C$.

## 2. Analytic curves in the carry relation

Let $G,F$ be convergent restricted power series on $\mathbb Z_2$ with values in $\mathbb Z_2$, so the coefficients tend to zero. Suppose $G$ is 1-Lipschitz, $G'$ never vanishes, and $(G(t),F(t))\in C$ everywhere. Then
$$
 F(t)=a+bG(t),\qquad -b\in\mathbb Z_2,\qquad a=D(-b). \tag{2}
$$

**Tangency.** At every $t$ there is a witness $q$ such that
$$
 F(t)+G(t)q=D(q),\qquad F'(t)+G'(t)q=0. \tag{3}
$$
Suppose the second equality fails for every witness at some $t_0$. By compactness and continuity, there are a ball $U$ around $t_0$ and an integer $E_0\ge0$ such that $v(F'(t)+G'(t)q)\le E_0$ for every witness at every $t\in U$. Shrink $U$ until the divided differences of $F,G$ there differ from their derivatives at the first argument by elements of valuation greater than $E_0$. This is uniform by the convergent power series, since divided differences of the monomials have integral coefficients. For solutions $(t,q),(t',q')$ in this ball,
$$
 q\equiv q'\pmod {2^m}\quad\Longrightarrow\quad
 t\equiv t'\pmod {2^{m-E_0}}. \tag{4}
$$
Indeed $F(t')+G(t')q-D(q)$ vanishes modulo $2^m$ by the Lipschitz bound in $q$, and division by $t'-t$ proves (4) when the arguments differ.

Fix an arbitrarily large integer $s$. There exists $L$ with at least $s$ indices $0\le j<L$ satisfying $2^L\mid j2^j$. Start with $L=1,j=0$. Replace $L$ by $2^L+L$, shift each old index by $2^L$, and include zero again. This preserves the required divisibility at shifted indices.

Put $P=2^L>E_0$. For $h=0,\ldots,P-1$ let $J=P+h$ and $m_h=J+L$. Group the solutions by $G(t)\equiv h\pmod P$. For each of the $s$ indices just found, flipping bit $J+j$ in the witness preserves the equation modulo $2^{m_h}$ since
$$
 2^{m_h}\mid (J+j-G(t))2^{J+j}.
$$
For each group take the union $V_h$ of the residue classes modulo $2^{m_h}$ obtained from **actual** witnesses by all $2^s$ flips, including the empty flip. For a common residue in two such collections, the corresponding actual witnesses agree modulo $2^P$, since flips occur only at positions at least $P$. By (4) and $P-E_0\ge L$ for large $s$, the $t$ values agree modulo $2^L$, forcing the same group.

Within a group, two actual witnesses whose sets of flipped residues intersect also agree modulo $2^P$. Thus their parameters agree modulo $2^{P-E_0}$. For large $s$ this implies $G(t)\equiv G(t')\pmod {2^L}$. More importantly, the unflipped witnesses differ modulo $2^{m_h}$ only at the distinguished positions. The divisibility above makes either one an approximate witness at the other parameter modulo $2^{m_h}$. The same divided-difference argument as for (4), using the actual witness at the first parameter, gives $t\equiv t'\pmod{2^{m_h-E_0}}$.

Normalize 2-adic measure so a class modulo $2^m$ has measure $2^{-m}$. Each distinct parameter class modulo $2^{m_h-E_0}$ meeting group $h$ therefore requires at least $2^s$ separate witness classes modulo $2^{m_h}$ in $V_h$. The measure of $U$ is at most $2^{E_0-s}\sum_h\mu(V_h)\le 2^{E_0-s}$. As $s$ grows this contradicts the positive measure of $U$. This proves (3).

**Rigidity.** The required witness is now the analytic function $q(t)=-F'(t)/G'(t)$ locally. If $q'(t)\ne0$, set $t'=t+2^r$. For all sufficiently large $r$ the first differing bit of $q(t')$ and $q(t)$ has index $m=r+v(q'(t))$. Choose arbitrarily large $r$ with $m$ opposite in parity to $G(t)$. The first differing bit gives
$$
 v\big(D(q(t'))-D(q(t))-G(t)(q(t')-q(t))\big)=m,
$$
because the coefficient $m-G(t)$ is odd. But by (3) the expression is $F(t')-F(t)+(G(t')-G(t))q(t')$, of valuation at least $2r-O(1)$ by cancellation of the linear term. This is impossible. Thus $q'$ vanishes everywhere. It is constant on a neighborhood of zero by its power series there in characteristic zero. It follows that (2) holds there. Since $F,G$ are single power series on the full ball, equality extends to the full ball by uniqueness of the coefficients at zero.

## 3. Application to Frobenius

Suppose (1) holds. Let $\chi$ be the 2-adic cyclotomic character. For any Galois element $g$,
$$
 \left(\chi(g),\sum_i c_i\operatorname{tr}\rho_i(g)\right)\in C. \tag{5}
$$
Indeed, in each finite quotient by a sufficiently small open normal subgroup, [Chebotarev](https://live.ocw.mit.edu/courses/18-785-number-theory-i-fall-2021/mit18_785f21_lec28.pdf) supplies arbitrarily large unramified primes representing the conjugacy class of $g$. Conjugate the lifts to approach $g$ in the simultaneous representations and character. Traces are unchanged and $\chi(\mathrm{Frob}_p)=p$. Apply Section 1. In particular the trace combination is always in $\mathbb Z_2$.

Choose an open normal subgroup on which all the matrices are congruent to the identity modulo $4\mathcal O_E$ and $\chi\equiv1\pmod4$. This exists by continuity and the open normal neighborhood basis. There are arbitrarily large primes $p$ splitting completely in the corresponding finite extension. Take such a prime outside the exceptional set and $g=\mathrm{Frob}_p$. Set $A_i=\rho_i(g)$. On $t\in\mathbb Z_2$ define
$$
 G(t)=p^t,\qquad F(t)=\sum_i c_i\operatorname{tr}(A_i^t).
$$
These are single restricted power series by the binomial expansion. Indeed the coefficients of $\binom{t}{j}(A_i-I)^j$ have valuation at least $2j-v_2(j!)\ge j$, and likewise for $G$. The latter is 1-Lipschitz with $G'(t)=p^t\log_2^{\mathrm{adic}}p\ne0$ since the first term of the 2-adic logarithm strictly dominates the rest for $p\equiv1\pmod4$. Equation (5) for $g^t$ at nonnegative integer $t$ and continuity give the carry relation on the full ball. The coefficients of $F$ lie in $\mathbb Q_2$ because its values do, by taking successive difference quotients at zero. Apply (2).

At nonnegative integers $t$, each trace is the sum of the $t$th powers of its eigenvalues with multiplicity. Distinct nonzero exponential sequences are linearly independent by the Vandermonde determinant. Thus in $F(t)=a+b p^t$, each of $a,b$ is a sum of the fixed rational coefficients $c_i$ with multiplicities between zero and $d_i$. Only finitely many pairs are possible as $p$ varies. Some pair occurs for unbounded primes. Then $R_p=a+bp$ and $0<R_p<p+2$ imply $0\le b\le1$.

If $b=0$, (2) forces $a=0$. If $b=1$, it forces $a=D(-1)=2$ by the 2-adic geometric sum. Both contradict strictness. Otherwise write $b=u/d$ in lowest terms with $0<u<d$ and $d$ odd, since $-b\in\mathbb Z_2$. We have $da\in\mathbb Z$ from $R_p=a+bp$. But $dD(-u/d)$ is not an ordinary integer, as proved in [the suffix calculation, Section 2](endpoints.md). Explicitly, with $\ell$ the order of two modulo $d$, $B=2^\ell-1$ and $A=uB/d$, its value is
$$
 dD(-u/d)=\frac{-dD(A)+\ell 2^\ell u}{B}.
$$
The denominator is divisible by $d$ while the numerator is congruent to $\ell u\not\equiv0\pmod d$ since $0<\ell<d$. This contradicts (2) and proves the proposition.

## 4. Relevance of the suggested document

The [six-page index](https://www.alphaxiv.org/abs/2612.anonymous-solutions-to-langlands-reciprocity.pdf) points to the [Sato–Tate result statement](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L37664-L37670). Its [field clause](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L24297-L24301) uses Galois or automorphic data. The [equidistribution definition](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L6583-L6588) tests fixed continuous class functions. Even assuming the indexed statements, equidistribution for fixed tests would not by itself force [the one-sided target](target.md) of width $1/k$. For example, changing a uniformly distributed sequence by moving every point in that interval to its endpoint changes each value by at most $1/k$, preserving uniform distribution while removing every open-interval hit.

The proposition blocks a direct trace realization even before this quantitative issue. It does not address nonlinear encodings or other families of representations.
