# A stationary-point bound in rank six

**Proposition.** The supremum of the weighted odds ratio for binary matroids of rank at most six is strictly less than $25/21$. The same holds by corank. This is weaker than the proposed $8/7$. The proof uses the sharp rank-five theorem and its equality statement in [the certificate notes](small-ranks.md).

## Existence of a maximizer

There are finitely many simple binary matroids of bounded rank up to isomorphism. As in the certificate notes one may simplify, since parallel copies of the marks only move the ratio towards one. The supremum is finite. For example, take any basis containing both marks and a second containing neither. Exchange the second mark symmetrically with an element of the second basis, giving a pair with one mark each and the same product weight. Such an exchange exists since the fundamental circuit of the mark in the second basis must contain an element outside the hyperplane spanned by the first basis minus that mark. There are at most six choices to undo the exchange, giving an upper bound of six.

Suppose the supremum $R$ is at least $25/21$. Choose a smallest simple matroid and marked pair with that supremum. Take a sequence tending to it. Rescale the mark weights so the two diagonal cells of the membership table have equal mass, and similarly the two off-diagonal cells. Indeed multiplying rows and columns by positive factors allows these two equalizations simultaneously. As the ratio tends to a finite positive value, all four normalized masses stay bounded away from zero. Pass to a subsequence on which the distribution on bases converges.

Let $F$ be the surviving bases. The limiting distribution is an ordinary positive weighting on a face. To see this, project the log-weight vectors onto the span of differences of incidence vectors of members of $F$. These projections converge because their inner products with a spanning set are convergent log probability ratios. The perpendicular parts give equal scores on $F$, and every other basis eventually has strictly smaller score. One such perpendicular part thus exposes $F$, and the limiting projection realizes the weights there.

If the face is proper, maximizing an additive score on bases produces the direct sum of the minors obtained by restricting successively to each prefix of score levels in decreasing order and contracting the preceding prefix. Indeed the score is a constant plus the sum of positive level gaps times prefix counts, and each prefix rank can be attained simultaneously by extending bases. A proper face forces at least two nonempty level sets. If the marks lie in different summands the limiting ratio is one. Otherwise the summand containing both gives the limiting ratio on a smaller binary matroid, contradicting minimality after simplification. Thus the maximum is attained at positive weights. Its rank is six by the rank-five bound.

## Derivatives and contractions

For an unmarked element $h$ let $a,b,c,d$ denote its conditional inclusion probabilities given mark states $11,10,01,00$ respectively. Differentiating the log ratio in $\log w_h$ gives
$$a+d=b+c.$$
Conditioning on $h$ being present contracts it. The rank-five bound on the resulting table gives
$$R ad\le(8/7)bc,\qquad (b-a)(c-a)=bc-ad\ge bc/25.$$
This inequality holds also for degenerate tables, as symmetric exchange rules out a positive numerator with zero denominator.

If $a>0$, both $b,c$ are positive. Indeed, conditioning on one mark being present gives a rank-five pair bound for the other mark and $h$, namely
$$a(1-b)\le(8/7)b(1-a),\qquad a(1-c)\le(8/7)c(1-a).$$
In particular $a/b,a/c\le8/7$. Both cannot exceed one since their excess product would be at most $1/49<1/25$. Hence both are below one, and AM–GM gives
$$
2-a/b-a/c\ge2/5,\qquad
a\le(4/5)\frac{2bc}{b+c}\le(4/5)\frac{b+c}{2}.
$$
The last inequality comparing $a$ with $2(b+c)/5$ also holds if $a=0$. Sum over $h$. The left sum is four and the right sum is four, by the fixed basis size. Thus every inequality in this comparison is tight. No $a$ vanishes since this would force $b=c=d=0$ for a nonloop. It follows that $b=c$, $a=4b/5$, $d=6b/5$ for every $h$, and every contraction by an unmarked element attains exactly $8/7$.

## Incompatible equality configurations

Represent the simple matroid by distinct binary vectors. In each contraction there are no unmarked vectors parallel to either mark, by the rank-five equality statement. In particular no two distinct unmarked vectors differ by a mark. After coalescing unmarked parallel classes the contraction has eight ordinary vectors in four pairs differing by one of the two marks, called its tip. The tip is determined by the ratio of the two single-mark cell weights with mark weights stripped off. For the tip alone versus the other mark alone this ratio is $16/56=2/7$, since the eight ordinary class weights are equal. Both cells use four ordinary elements. The stripped ratio is independent of which $h$ was contracted, since $b=c$ for every $h$. Thus the same mark $e$ is the tip throughout.

Let $T$ be the set of unmarked vectors. Given distinct $u,h\in T$, after contracting $h$ the partner of the image of $u$ must be represented by $u+e$ or $u+e+h$. The first is forbidden, so $u+e+h\in T$. Hence $W=\{0\}\cup(T+e)$ is a binary subspace. It does not contain $e$ because $0\notin T$. As $T\subseteq e+W$, no sum of two members of $T$ lies in $T$. Contracting one member therefore merges no two others. This forces $|T|=9$, whereas $|W|=10$ is not a power of two. This contradiction proves the proposition.
