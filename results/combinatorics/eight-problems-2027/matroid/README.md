# Sharp weighted binary correlation bounds in ranks four and five

For a binary matroid of rank at most four, the weighted odds ratio is at most **9/8**. For rank at most five it is at most **8/7**. Both bounds are attained. The same statements hold with corank in place of rank by duality (take complements and invert all weights). We give exact finite certificates and characterize equality below. We also prove 8/7 in all ranks for the designated pair of the binary spike construction.

The general conjecture of [Huh, Schröter and Wang](https://arxiv.org/abs/1806.02675) remains unresolved here. See also [McBee](https://hexagonmath.org/pdf/2612.01434v1). We make no priority claim.

## Reductions

Write $N_{ij}$ for the weight of the bases containing the first and second marks according to bits $i,j$, respectively. Each basis has weight the product of its element weights. The ratio is $N_{11}N_{00}/(N_{10}N_{01})$, for positive denominator. We can assume positive numerator. Loops can be removed. Parallel marks force zero numerator. For unmarked parallel classes replace all members by one with their total weight. Unmarked copies of a mark can also be dropped for an upper bound. Indeed give the marks unit weight, which has no effect on the ratio, and write $I,S,P,Q$ for $N_{11},N_{00},N_{10},N_{01}$ before adding a copy of the first mark of weight $w$. The numerator and denominator increase by the same $wIP$, so this cannot produce equality above one unless the copy is absent. The other mark is symmetric.

Choose coordinates over the binary field taking the marks to 1 and 2, using ordinary binary expansion for vectors. For smaller rank we can append independent coloops of weight one to reach the desired rank without changing the ratio. An absent vector has weight zero. Thus one homogeneous polynomial inequality on a full set of possible vectors suffices.

In rank five also omit point 3, the sum of the two marks. If it is added with weight $w$, then $I$ stays fixed, $P,Q$ increase by $wI$ each and $S$ increases by at most $w(P+Q)$. Indeed whenever 3 completes an independent four-set to a basis, at least one mark completes it. Consequently $8PQ-7IS$ increases strictly if $w>0$ and $I>0$.

## The finite polynomial certificates

Let $A=PQ$ and $B=IS$. For rank four take $(p,q)=(9,8)$, for rank five take $(8,7)$. The group $G$ of invertible binary linear transformations preserving the unordered pair of marks preserves both products. Write $[f]$ for the group average of $f$. Both checkers establish an identity
$$pA-qB=\sum_j c_j [x^{D_j} f_j(x)^2]+R(x)$$
with $c_j>0$, monomial multipliers and coefficientwise nonnegative remainder $R$. All terms are nonnegative on the closed orthant. The checkers need no optimizer, external data or floating-point approximations.

Run in this directory with assertions enabled.

~~~sh
python3 -IS check.py
g++ -std=c++17 -O3 rank5.cpp -o /tmp/check5
/tmp/check5
~~~

**Rank four.** The Python checker computes both products by explicit basis enumeration. Each of the 22 records in squares.json supplies numerator, denominator, the variable list for $D$, and a list of terms (variable indices followed by signed coefficient) for $f$. The checker multiplies by 192 and subtracts every transformed square. There are 6,452 strictly positive remainder coefficients.

**Rank five.** The 28 variables are indexed by 4 through 31. Every degree-eight monomial of interest has exponents at most two and is encoded by two bit masks, support and repeated variables. The first line of rank5.txt gives 1,303 orbit representatives, 488 squares and common denominator $420000000000000$. The representatives come first as mask pairs. Each square line gives its positive numerator, the two masks of $D$, the term count, then pairs of a squarefree mask and signed coefficient. Its terms avoid the multiplier support.

The checker generates all 21,504 maps by choosing the ordered images of the marks and completing them to a basis. For each representative it checks orbit disjointness and computes the two product coefficients by placing the repeated indices on both sides and splitting the single indices in every way. Independence is checked by explicit binary span. The total coefficients over the listed orbits are 97,140,736 for $A$ and 86,704,128 for $B$. Each total is independently compared with the relevant product of basis counts at unit weights. Since each product has nonnegative coefficients, no monomial of either product can be missing. The index used for lookup is the combinatorial number system on a sorted eight-element multiset, adding the zero-based position to each successive index after subtracting four.

The check accumulates **sums of coefficients per orbit**. Group averaging does not change these sums. For an invariant polynomial the sum divided by orbit size is the common coefficient. The checker subtracts the unaveraged square contributions from the scaled orbit sums and checks every remainder, including the nine zeros. This avoids expanding 21,504 copies of each square. Integer column sums are bounded by $10^{14}$, and the scaled budget computations fit signed 128-bit arithmetic by the explicit input checks.

**Discovery.** We started with binomial squares, solved the linear program on orbit sums, and used its dual functional $L$ to obtain more squares. For fixed multiplier $D$ and compatible squarefree monomials $u,v$, a negative eigenvalue of the matrix $L(x^Duv)$ gives a polynomial with negative evaluated square. Rounding the eigenvector and adding that column iteratively sufficed. In rank five the large degree-four block was split using the characters of the 64 maps that add arbitrary mark combinations to the other three basis vectors. At the sharp value we allowed slack off the spike orbits, then solved the tight linear equations exactly. The distributed certificates contain the resulting integers.

## Equality in the certificates

Rank four is checked directly by check.py. For each support with $IS>0$, discard any support containing a positive remainder monomial or making a square with positive multiplier have terms of just one sign. Exactly eight supports remain. These are the orbit of $\{4,5,8,9,14,15\}$. Linear binomials with nonzero multipliers force all six weights equal by connectivity. The basis counts then give equality.

In rank five every tight orbit has a representative supported in
$$U=\{4,5,8,9,16,17,30,31\},$$
as checked in rank5.cpp. Thus at equality, the union of **any** unmarked basis $T$ and **any** three-set completing the two marks must lie in an image of $U$. Otherwise their product in $B$ has positive remainder coefficient. Fix $T$. In an image of $U$ there are four pairs differing by the same mark $e$, projecting to four distinct nonzero points modulo the marks. A basis of size five inside it must double at least one pair, and cannot double two since two doubled pairs are dependent. Hence $T$ determines $e$ by the unique pair projecting to the same point. The whole image is $T\cup(T+e)$. Every unmarked vector in the support has nonzero projection and extends to a basis of the projected configuration, so all lie in this one image. Omitting a point would give corank at most four and ratio at most $9/8$. The next calculation forces equal weights and checks attainment.

## A proof for the designated spike pair in every rank

Use the binary family of Section 5 of Huh, Schröter and Wang. Take a basis $e,u_1,\ldots,u_k$ and marks $e,f=\sum u_i$, with unmarked legs $u_i,u_i+e$ of weights $a_i,b_i>0$ for $k\ge2$. The support $U$ is this family with $e=1$ and $u_i=4,8,16,30$ so their sum is 2. Put
$$
s_i=a_i+b_i,\quad h_i=a_ib_i/s_i^2,\quad
H=\sum 1/s_i,\quad T=\sum s_i h_i,\quad
O=(1-\prod_i ((a_i-b_i)/s_i))/2,
$$
where the product means $\prod_i((a_i-b_i)/s_i)$. Divide every basis count by $\prod s_i$. Then
$$P=1,\qquad I=H,\qquad S=T,\qquad Q=O+HT-\sum h_i.$$
Indeed with $e$ only one takes a transversal, with both marks one omits one leg, and with neither one doubles a leg. With $f$ only one either takes a transversal of odd parity or doubles one leg and omits another. These descriptions follow by projection modulo $e$, where any $k-1$ legs and $f$ form a basis, and a doubled leg supplies $e$.

We need $HT+8O-8\sum h_i\ge0$. Let $x_i=2\sqrt{h_i}$ and $D=\prod\sqrt{1-x_i^2}$. By Cauchy–Schwarz, four times the left side is at least
$$F=(\sum x_i)^2+16(1-D)-8\sum x_i^2.$$
Write $L=\sum x_i$, $S_2=\sum x_i^2$. If some $x_i=1$, then $F\ge(S_2-4)^2$ since $L\ge S_2$. For $k\le4$, pad by zeros and use AM–GM to get $16D\le(4-S_2)^2$, hence $F\ge L^2-S_2^2$. This gives equality for positive coordinates only at four ones.

For $k\ge5$, induct on $k$ on the closed cube. Zero coordinates reduce the dimension. At an interior minimum take a smallest coordinate $x$ and put $r=1-x^2$. The first and second partial derivatives in that coordinate imply
$$D=r(1-L/(8x))\le3r/8,\qquad D\ge 7r^2/8.$$
Thus $r\le3/7$, but $D\le r^{k/2}\le r^2\sqrt{3/7}<7r^2/8$, impossible. This proves nonnegativity in every dimension. With positive weights equality requires four balanced legs and equality in Cauchy–Schwarz, forcing all $s_i$ equal. Conversely these weights give $8/7$. Mark weights are arbitrary throughout.

This last argument concerns the specified pair. It does not reduce arbitrary high-rank binary matroids to spikes.

## Extending the rank and corank results by decomposition

For any $C\ge1$, the property that all weighted pair ratios are at most $C$ is closed under direct sums and matroid 2-sums. Direct sums give independent factors. For a 2-sum identify a nonloop noncoloop port in each factor and delete it. Its bases are obtained by taking a basis on each side, with exactly one containing the port, and stripping the port. Give the ports weight one. The number of elements on each side identifies which side used its port, so every resulting basis is counted once.

Two marks on the same side therefore reduce to that factor with effective port weight equal to the ratio of the opposite side's basis totals excluding versus including the port. For marks on different sides, let $X,Y$ be the two local two-by-two tables, with rows recording the mark and columns the port, in order zero, one. The new table is $XJY^T$ where $J$ swaps zero and one. A positive determinant requires opposite nonzero determinant signs for $X,Y$. Assume $X$ has positive determinant. Its four entries are positive by the local bound and the determinant sign. Each column of the product is a nonnegative linear combination of the two columns of $X$. Hence the ratio of its bottom entry to its top entry lies between the two corresponding ratios for $X$. Dividing the larger endpoint by the smaller gives exactly the local odds ratio for $X$. The case with $Y$ positive follows by transposition.

Consequently any iterated direct sum or 2-sum of binary pieces each of rank or corank at most five satisfies the conjectured bound, even with no global rank or corank limit.
