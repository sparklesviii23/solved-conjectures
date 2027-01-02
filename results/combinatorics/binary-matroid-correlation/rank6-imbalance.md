# A stronger rank-six bound from unequal cell masses

**Result.** In rank or corank at most six, the supremum of the weighted binary odds ratio is strictly below $59/50$. This improves [the stationary-point bound](rank6.md), while leaving a gap to $8/7$. The proof uses a further rank-five certificate and a scalar inequality of McBee.

## A refinement depending on the cell ratio in rank five

Set the two mark weights to one. Use $I,P,Q,S$ for the masses of bases with both marks, only the first, only the second and neither respectively. Put
$$
\beta=7.68091,\qquad \eta=0.08432.
$$
In rank at most five,
$$
7IS\le\beta P Q+\eta(P^2+Q^2).\tag{1}
$$
This strengthens $8PQ\ge7IS$ for sufficiently comparable $P,Q$. The inequality is symmetric in the two marks, and its strength depends on their imbalance. Both marks must have unit weight when interpreting (1).

It suffices to check independent marks in rank five, since parallel marks give $I=0$ and unit-weight coloops pad the rank. As before, simplify the ordinary columns and omit the marked plane. In detail, adding an ordinary copy of the first mark of weight $w$ leaves $I,P$ unchanged and adds $wI,wP$ to $Q,S$. The slack in (1) increases by $wI((\beta-7)P+2\eta Q+\eta wI)\ge0$. The other mark is symmetric. Adding the sum point increases both single-mark masses by $wI$ and $S$ by at most $w(P+Q)$ while leaving $I$ unchanged, so the slack cannot decrease. These arguments use counts at the fixed ambient rank and handle zero cells too.

With marks 1 and 2, the remaining vectors are indexed 4 through 31. Run in this directory with assertions enabled

~~~sh
g++ -std=c++17 -O3 imbalance.cpp -o checkimbalance
./checkimbalance
~~~

The checker verifies an orbit-averaged sum of squares plus a nonnegative remainder exactly as in [the rank-five notes](small-ranks.md), with one more positive polynomial $P^2+Q^2$. The 1,470 disjoint orbits have total coefficients $97\,140\,736$, $86\,704\,128$ and $194\,281\,472$ respectively for $PQ,IS,P^2+Q^2$. Each total is independently checked by counting bases. The format of imbalance.txt extends that of rank5.txt with two final header integers $10^5\beta$ and $10^5\eta$. The checker accumulates orbit sums after multiplying by the common denominator. For each of 702 square records it subtracts the orbit sums of the specified monomial times the squared polynomial at the indicated positive multiplier. Every remaining coefficient is strictly positive on the enumerated orbits. All arithmetic in the check is integral.

For a record whose first mask is 1, use a Fourier square. In such a record the second mask $c$ is a six-bit character and the polynomial $f$ given by the list has degree four. For each six-bit $h=(h_1,h_2)$ with three bits in each component, let $L_h$ denote the binary linear permutation of the columns that adds bits $h_1\cdot v,h_2\cdot v$ to the first two bits of a column, where $v$ is its remaining three-bit vector. All operations on these bits are binary. These 64 permutations are in the averaging group, and $L_hL_k=L_{h+k}$. Write $\chi_c(h)=(-1)^{c\cdot h}$. The checker accumulates the orbit sums of
$$
\sum_h\chi_c(h) f (L_h f).
$$
They equal the orbit sums of the nonnegative expression $\big(\sum_h\chi_c(h)L_h f\big)^2/64$. Indeed, expand the square and average a pair of shifts by first applying the inverse of the first shift. Each relative shift occurs 64 times. This reduces the cost of checking large squares.

To find the certificate, the rank-five linear program was enlarged to include the new orbits, with $\beta,\eta$ variables and a linear objective weighting $\eta$ so as to target comparable cell masses. As in the original rank-five search, negative eigenvectors for the dual functional supplied additional squares, and the final rounded integers were checked independently of the optimizer.

## Applying the new bound to all contractions simultaneously

Suppose the supremum in rank at most six is $R\ge 59/50$. By the [positive maximizer argument](rank6.md) we may take a rank-six maximizer at positive weights. Set
$$
\rho=P/Q,\qquad T=\rho+\rho^{-1}.
$$
We first show $T<2.91$ by the binary scalar inequality [McBee, equation (4)](https://hexagonmath.org/pdf/2612.01434v1), also obtained in [the exchange note](fibers.md). Write $p=P/\sqrt{IS}$, $q=Q/\sqrt{IS}$ and $c$ for the similarly normalized mass of the intermediate sets completable separately by either mark. Thus the three class masses after normalization are $p-c,q-c,c$. Clearing denominators in the scalar inequality gives
$$
1\le pq-c^2+2c(p-c)(q-c).
$$
Here $pq=1/R\le w=50/59$, with $0\le c\le\min(p,q)<1$. Increase $p,q$ by a common factor until their product is $w$. This preserves $T$ and cannot decrease the right side. If $T\ge2.91$, the new sum is $\sqrt{w(T+2)}>2.039$. We would then have
$$
H(c)=1-w(1+2c)+(1+2\cdot2.039)c^2-2c^3\le0.
$$
This is impossible. At $d=3/16$, $H(d)=1293/15104000$ and $H'(d)=-1513/944000$. The exact expansion
$$
H(c)=H(d)+H'(d)(c-d)+(1+2\cdot2.039-4d-2c)(c-d)^2
$$
has quadratic coefficient at least two for $c\in[0,1]$. Thus $H(c)\ge H(d)-H'(d)^2/8>0$.

For each ordinary element write $a,b,c,d$ for its conditional inclusion probabilities in states $11,10,01,00$ respectively. At the maximum $a+d=b+c$. Write
$$
m=(a+d)/2,\qquad s=(d-a)/2,\qquad h=(b-c)/2.
$$
Then $s\ge0$. To see this if $a>0$, the rank-five theorem with either mark contracted gives $a/b,a/c\le8/7$ and $b,c>0$. Contracting the ordinary element gives
$$
(b-a)(c-a)=bc-ad\ge(1-8/(7R))bc>bc/49
$$
since $R>7/6$. Both $b,c$ are therefore above $a$, as having both below $a$ would give at most $bc/49$. The case $a=0$ is immediate.

In the contraction by the ordinary element, the four masses are $Ia,Pb,Qc,Sd$ up to a common factor. Apply (1), divide by $PQ$, and substitute $a=m-s$, $d=m+s$, $b=m+h$, $c=m-h$. This gives
$$
7R s^2 \ge (7R-\beta-\eta T)m^2
-2\eta(\rho-\rho^{-1})mh+(\beta-\eta T)h^2.\tag{2}
$$
The right side is a single positive definite quadratic form in $(m,h)$, the same for every contraction. Its two diagonal entries exceed $1/4$ and $7$, while the square of the off-diagonal entry is less than $1/10$ by the bounds on $R,T$.

Take the square root of (2) and sum over all ordinary elements. The fixed sizes of the four sets give $\sum s=1$, $\sum m=5$ and $\sum h=0$. The triangle inequality for the norm defined by the form gives
$$
\sqrt{7R}\ge5\sqrt{7R-\beta-\eta T}.
$$
Thus $R\le25(\beta+\eta T)/168<25(\beta+2.91\eta)/168<59/50$, a contradiction. Duality gives the same conclusion for corank at most six.
