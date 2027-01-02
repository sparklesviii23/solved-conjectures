# A quadratic inequality across ranks and a rank-seven bound

**Theorem.** For binary matroids of rank or corank at most seven the supremum of the weighted odds ratio is strictly below $597/500=1.194$. We prove this using a quadratic inequality that can be transferred from rank five through two successive increases of rank. The unrestricted $8/7$ conjecture remains open here.

Use $I,P,Q,S$ for the four basis masses in states $11,10,01,00$ with both marks given unit weight. Consider
$$
G(P,Q)=\beta P Q+\eta(P^2+Q^2),\qquad
\beta=7.11952,\qquad \eta=0.31807.
$$
We will show
$$
IS\le C_j G(P,Q)
\quad\text{in rank at most }j,\qquad
C_5=1/7,\quad C_6=25/168,\quad C_7=15/98.\tag{1}
$$
In particular for $P=Q$ this gives rank-seven ratio at most $15(\beta+2\eta)/98<1.188$.

## The base certificate

For $j=5$, run the checker from [the rank-six refinement](rank6-imbalance.md) in this directory.

~~~sh
g++ -std=c++17 -O3 imbalance.cpp -o checkimbalance
./checkimbalance
~~~

It checks both imbalance.txt and balanced.txt. The second certificate is the one for (1), with the same 1,470 monomial orbits and the same format including Fourier squares. All remainders after subtracting the 610 square records are strictly positive. The treatment of ordinary columns on the marked plane in the rank-six refinement applies unchanged since $\beta>7$ and $\eta>0$. This yields the base inequality with arbitrary positive weights.

## Transferring a quadratic inequality

The following argument works with any $\beta>2\eta>0$ for which the rank-five inequality holds and $C_5(\beta+2\eta)\ge1$. For the two steps $j=6,7$ set
$$
C_j=C_{j-1}\frac{(j-1)^2}{(j-1)^2-1}.
$$
Assume there is a violation of the rank-$j$ inequality. For fixed matroid and marked pair maximize $F=IS/G(P,Q)$ over positive weights. We may choose a maximizer of rank $j$ at positive weights as follows.

Start with a smallest violating matroid of rank at most $j$ and take a sequence tending to its supremum. This is finite since $F\le R/(\beta+2\eta)$ and the ordinary odds ratio $R=IS/(PQ)$ is less than $6/5$ by [McBee's binary upper bound](https://hexagonmath.org/pdf/2612.01434v1). As usual positive numerator forces positive denominator by basis exchange. The identity
$$
F=\frac{R}{\beta+\eta(P/Q+Q/P)}
$$
shows that $P/Q$ stays bounded above and away from zero. The two mark weights can temporarily be multiplied by the same factor to equalize the diagonal masses without changing $F$ or $P/Q$. Then all four normalized masses stay bounded away from zero.

Pass to a limiting distribution on a face as in [the positive maximizer argument](rank6.md). For a proper face, condition the original sequence on the surviving bases. These conditional distributions still tend to the same limit and are product-weight measures on a direct sum of smaller minors. If the two marks lie in different summands then $R=1$, precluding a violation. If they lie together, all other summands cancel in $F$, and resetting the two equal mark weights to one leaves $F$ unchanged. Thus a smaller minor would violate (1). For the full face the limiting log-weight projection from that argument gives positive weights. It preserves equality of the mark weights. Indeed the marks must be in the same connected component since otherwise $R=1$. They belong to a common circuit, and extending the circuit minus one of them to a basis allows exchange of those two marks. Thus their coordinate difference lies in the span onto which log weights are projected. Again reset their common weight to one. The rank must be $j$ by induction.

For each ordinary element let $a,b,c,d$ be its inclusion probabilities conditional on the four states $11,10,01,00$. Differentiation of $\log F$ at the maximum in its log weight gives
$$
a+d=2m,\qquad
m=\frac{(\beta PQ+2\eta P^2)b+(\beta PQ+2\eta Q^2)c}{2G(P,Q)}.
$$
In particular $m$ is a convex combination of $b,c$. Writing $s=(d-a)/2$ gives $ad=m^2-s^2$. Direct expansion shows
$$
G(Pb,Qc)=G(P,Q)m^2-
\frac{(\beta^2-4\eta^2)P^2Q^2}{4G(P,Q)}(b-c)^2
\le G(P,Q)m^2.
$$
Apply the lower-rank bound in the contraction by this ordinary element, whose four masses are $Ia,Pb,Qc,Sd$ up to a common factor. It follows that
$$
F(m^2-s^2)\le C_{j-1}m^2.
$$
Since $F>C_j$, if $m>0$ this gives $|s|>m/(j-1)$.

Here the sign matters. If $s<0$, then $d=m+s<(1-1/(j-1))m\le5m/6$. But deleting the second mark and comparing the first with the ordinary element gives
$$
b(1-d)\le(6/5)d(1-b),\qquad b\le(6/5)d.
$$
This is again McBee's binary bound, with zero-cell cases following by exchange. Similarly $c\le(6/5)d$, so $m\le(6/5)d$, impossible. If $m=0$ then $s=0$. Consequently $s\ge m/(j-1)$ for every element, strictly whenever $m>0$. Summing gives a contradiction since $\sum s=1$ and $\sum m=j-1$ by the fixed sizes. This proves (1).

## The rank-seven odds ratio

Put $T=P/Q+Q/P$. For $T<17/8$, (1) gives
$$
R\le\frac{15}{98}(\beta+\eta T)<\frac{15}{98}(\beta+17\eta/8)<597/500.
$$
Suppose $T\ge17/8$ and $R\ge597/500$. Use the scalar calculation in [the rank-six refinement](rank6-imbalance.md), now with $w=500/597$ and $\sqrt{w(T+2)}>1.858$. It would imply
$$
H(c)=1-w(1+2c)+(1+2\cdot1.858)c^2-2c^3\le0
$$
for some $0\le c<1$. At $d=0.204$ we have $H(d)=487369/9328125000$ and $H'(d)=-5689/9328125$. The coefficient of $(c-d)^2$ in the exact expansion through the linear term is $1+2\cdot1.858-4d-2c>1$. Thus $H(c)\ge H(d)-H'(d)^2/4>0$.

This excludes all such ratios. Strictness for the supremum follows by the fixed-rank positive maximizer argument of [rank6.md](rank6.md), and complementary bases with reciprocal weights give the result by corank.
