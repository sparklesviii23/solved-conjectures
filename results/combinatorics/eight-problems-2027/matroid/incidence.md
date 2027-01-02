# A necessary incidence condition for a binary violation

For a fixed pair of marks $e,f$ in a binary matroid, let $U$ be their two-dimensional span. Assume positive weight totals $I,S$ for bases with both and with neither mark, respectively, and take both mark weights to be one. On stripping the marks, the three types of intermediate independent sets of size $r-1$ that span the quotient by $U$ are indexed by the nonzero point of $U$ in their span. Call their total product weights $A_i$, $i=1,2,3$, indexing the directions $e,f,e+f$ respectively. Set
$$t=\sqrt{IS},\qquad a_i=A_i/t,\qquad r_i=\frac{a_i}{1+a_i}.$$

Sample a stripped lower basis (both marks present) according to its conditional product weight. Write $p_i$ for the probability that it can be extended by one ordinary element to a type-$i$ intermediate. Similarly, sample an upper basis (neither mark present), and let $q_i$ be the probability that one ordinary element can be removed to reach a type-$i$ intermediate. Define $m_i=(p_i+q_i)/2$.

**Proposition.** If the odds ratio exceeds $8/7$, the type with largest $A_i$ has $m_i>7/8$. Moreover, among the two types with largest $A_i$ at least one has $m_i>15/16$. Ties may be decided arbitrarily. In particular either failed test certifies the conjectured bound for that weighted pair in any rank.

## Retaining the support costs in the exchange inequality

Use the exchange identity and notation of [McBee, equation (2), pp. 3–4](https://hexagonmath.org/pdf/2612.01434v1). Choose any two classes $i,j$, with $k$ the remaining one. McBee's retained middle family can be made the union of exactly $i,j$ by taking the excluded direction as one of the marks. Changing the two distinct marked directions within $U$ leaves $I,S$ and the three intermediate classes unchanged. The retained classes in lower and upper cliques are the same two global classes. For an upper basis $B$, the two coordinates of the marks at a removed element in the basis $B$ give a functional on $U$ whose kernel is exactly the line of the intermediate set. This also sees the class correspondence in the dual formulation of the upper cliques.

Write $L_i,L_j$ for the sums of McBee's balancing variables $W_B$ over each retained class, so $L_i+L_j=t$. For unweighted inputs the lower class-$i$ totals have sum $L_i/\sigma$, with at most $p_i I$ nonzero terms, where $\sigma^2=t/I$. Thus their sum of squares is at least $L_i^2/(p_i t)$. Similarly the upper totals give $L_i^2/(q_i t)$. Keeping these factors in the passage from (2) to (3) gives
$$
\sum_{h\in\{i,j\}} L_h^2\left(\frac1{A_h}+\frac{c_h}{t}\right)\le t+A_k,
\qquad c_h=\tfrac12(p_h^{-1}+q_h^{-1})\ge1/m_h.
$$
Absent classes are omitted. Every present intermediate lies between some lower and upper bases by exchange, so both incidences are positive. Rational weights follow by parallel replication and common rescaling, just as on p. 5 of that preprint. The fractions of lower and upper bases admitting a class then become exactly the corresponding conditional product-weight probabilities. Continuity on a fixed support handles positive real weights.

Cauchy–Schwarz now gives
$$
\frac{a_i}{1+c_i a_i}+\frac{a_j}{1+c_j a_j}+r_k\ge1.
$$
In particular, writing $s=\sum r_i$, for any two retained classes
$$
s-1\ge\sum_{h\in\{i,j\}}
\frac{(1-m_h)r_h^2}{m_h+(1-m_h)r_h}. \tag{1}
$$
The summand for an absent class is zero.

## The available slack is small

Write $a=a_1,b=a_2,c=a_3$, $X=a+c$, $Y=b+c$. A violation gives $XY<7/8$. Put $h=1-c>0$. If $h^2\ge XY$, the function
$$\frac1{1+a}+\frac1{1+b}=\frac{2h+X+Y}{h^2+h(X+Y)+XY}$$
is nonincreasing in $X+Y$ at fixed $XY$ and $c$. For $c>0$ the maximal sum occurs at one of $X,Y$ equal to $c$. There $s\le1$ because the two remaining nonnegative parameters have product $XY-c^2<1$. For $c=0$ the same conclusion follows from $ab<1$. This case is impossible for a violation because (1) gives $s\ge1$, and the product inequality is strict.

Thus $h^2<XY$. The displayed reciprocal sum now increases with $X+Y$, so its minimum occurs at $X=Y=d=\sqrt{XY}$. A further Cauchy–Schwarz bound yields
$$
s-1\le 2-\frac2{1+d-c}-\frac1{1+c}
\le2-\frac{(1+\sqrt2)^2}{2+d}
<2-\frac{(1+\sqrt2)^2}{2+\sqrt{7/8}}<\frac1{69}.
$$
The final numerical comparison is exact. After clearing and squaring positive sides twice it reduces to $274818^2-14\cdot73432^2=33312388>0$.

The largest $r_i$ is at least $1/3$. If its $m_i\le7/8$, its contribution to (1) is at least $r_i^2/(7+r_i)\ge1/66$, impossible. If both largest classes have $m_i\le15/16$, their average $r_i$ is at least $1/3$. By convexity and monotonicity of $x^2/(15+x)$ on $x\ge0$, their combined contribution is at least $2(1/3)^2/(15+1/3)=1/69$, again impossible.

These incidence conditions do not force a contradiction for all matroids. In a sufficiently rich configuration a direction can be available in every lower clique and in nearly all upper cliques.
