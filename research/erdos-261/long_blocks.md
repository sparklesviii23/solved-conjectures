# A uniform span bound from the successive carries

This is a research draft for the finite-sum question in Erdős 261(ii). It gives necessary conditions on **every** exact word, with no upper restriction on its span. It does not prove that a word exists.

All logarithms are binary. Write $H$ for the last selected index, $s=H-n$, $k$ for the number of selected indices, and $o=s-k$ for the number of omissions in $(n,H]$. Let $M=\lceil\log(2H+2)\rceil$.

**Theorem.** For either choice $L=k$ or $L=o+1$, one has
$$
 s\ll M L\,\frac{\log\log(4L)}{\log(2L)}. \tag{1}
$$
The constant is absolute. In particular $s=o(L\log H)$ whenever $L\to\infty$. Along any family where $s/\log H\to\infty$, both the number of terms and the number of omissions are larger than $s/\log H$ by a factor tending to infinity.

The main step is Section 3, which treats even extremely short lists of indices compared to the number of bits of $H$. It combines exact divisibility with a packing bound for sums of powers of two. Section 4 handles much longer lists using a rational approximation estimate.

## 1. Two lists with the same carry law

Use decreasing indices $J_0>\cdots>J_L\ge0$, beginning at $J_0=H$. Put $g_i=J_{i-1}-J_i$. For both lists we have integer carries
$$
 2^{g_{i+1}} C_{i+1}=J_i+C_i,\qquad
 0\le C_i\le H+1. \tag{2}
$$

* For the selected list, take the $k$ selected indices in decreasing order and append $n$. Start at $C_0=0$ and end at $C_L=n$. At any intermediate $J_i$, $C_i$ is the sum of the terms strictly above $J_i$, scaled by $2^{J_i}$. It is integral by subtraction from the prescribed total, and strictly below $J_i+2$ by the infinite tail bound.
* For the omitted list, take $H$, the $o$ omitted indices in decreasing order, and $n-1$. Start with $C_0=2$ and end at $C_L=1$. Indeed the entire unused tail after $n$ has mass $2/2^n$. It consists of the omitted terms together with the tail after $H$, of mass $(H+2)/2^H$. Thus the first numerator in (2) is $H+2$. Integrality at the omitted indices follows as above by subtracting lower terms from $2/2^n$. The intermediate mass excludes $J_i$ itself and is at most the entire tail $J_i+2$. Since $J_i\le H-1$ this suffices.

In both cases $1\le g_i\le M$ by (2). The gap sum is $s$ or $s+1$, respectively. These identities apply also at $n=1$ when all selected indices exceed the start, as they must for a sum with at least two terms.

**A short consequence.** For $M\ge 8$ four consecutive gaps cannot all be greater than $M/2+1$. Indeed denote them by $g_1,\ldots,g_4$ locally, and write $P_i=J_i+C_i$. The three integers $P_1,P_2,P_3$ are multiples of $2^{\min(g_2,g_3,g_4)}$ and differ by at most $2M+2^{M/2-1}$, strictly less than that modulus for $M\ge8$. Hence they equal a common $P$. Now $C_2=P/2^{g_2}$ and $C_3=P/2^{g_3}=C_2+g_3$. Thus $g_2>g_3$ and $C_3\ge2 C_2$, implying $g_3\ge C_2$. But $C_2=C_1+g_2\ge g_2$, a contradiction.

## 2. A packing lemma

For arbitrary fixed real numbers $a_1,\ldots,a_d$ and $R\ge2$, any subset of
$$
 [-R,R]\cap\left\{\sum_{j=1}^d a_j2^{u_j}:u_j\in\mathbb Z\right\}
$$
with pairwise distances at least $1/2$ has size at most
$$
 \big(C d^3(1+\log(dR))\big)^{d} \tag{3}
$$
for an absolute $C$. Crucially, the coefficients may be very large and of either sign.

To prove this, choose one expression for each point. First take the expressions whose terms are bounded in magnitude by $2R$. Each coordinate has $O(1+\log(dR))$ possibilities at magnitude at least $1/(16d)$, since nonzero magnitudes double. All smaller terms together have magnitude at most $1/16$, so the retained choices identify the point by separation.

Otherwise the largest magnitude $U$ is above $2R$. If $d=1$ this is impossible. Some other term has magnitude between $U/(2d)$ and $U$, since the others must cancel more than $U/2$. For any ordered pair of coordinates, the difference of these exponents lies in an interval of length $\log(2d)$, regardless of the coefficient ratio. Fix that difference and replace the two coordinates by their sum, one new coefficient times a power of two. There are $O(d^2(1+\log d))$ choices for this reduction. Induction on $d$ proves (3), increasing $C$ if needed. Zero coefficients cause no difficulty.

## 3. Short lists, including arbitrarily slowly growing $L$

Assume $\log L\le\sqrt M$. It suffices to treat $L$ tending to infinity, as the trivial gap bound handles bounded $L$. Take a sufficiently small fixed $\eta>0$ and set
$$
 B=\left\lfloor\eta\frac{\log L}{\log\log L}\right\rfloor,
 \quad G=\lceil M/B\rceil,\quad h=\left\lfloor\frac{G}{3(B+1)}\right\rfloor .
$$
For all sufficiently large $L$, $B\ge2$, $h\ge1$ and $G\gg (\log L)\log\log L$. Also $\log M=o(G)$ uniformly, since $M\ge(\log L)^2$.

Consider the indices $0\le r<L$ with $g_{r+1}\ge G$. For $r\ge B$ let $D_{r,j}=J_{r-j}-J_r$ for $1\le j\le B$. First set aside $r<B$ and those with $D_{r,B}<M$. The total of their outgoing gaps is $O(BM+LM/B)$. Indeed in each consecutive group of $B$ indices, the last such $r\ge B$ has preceding $B$ gaps of total length below $M$, covering all earlier outgoing gaps in the group. Its own gap is at most $M$. The first $B$ indices cost at most $BM$.

For every remaining $r$ under consideration, iterating (2) backwards through $B$ gaps gives
$$
 J_r+\sum_{j=1}^B J_{r-j}2^{-D_{r,j}}+C_{r-B}2^{-D_{r,B}}
    = 2^{g_{r+1}} C_{r+1}. \tag{4}
$$
Here $0\le C_{r-B}2^{-D_{r,B}}\le1$. Write $X=J_0$. Define
$$
 Z_r=(J_r-X)+\sum_{j=1}^B(J_{r-j}-X)2^{-D_{r,j}}+C_{r-B}2^{-D_{r,B}}.
$$
Since $|J_i-X|\le LM$ and the positive distances $D_{r,j}$ are distinct, $|Z_r|\le 2LM+1$.

Partition the indices by recording for each $j$ the bin of width $h$ containing $D_{r,j}$, in the range from 1 to $BM$. Within a group let $b_j$ be the upper end of its bin, and let the matrix $V$ have columns $V_{r,0}=1$ and $V_{r,j}=2^{b_j-D_{r,j}}$ for $1\le j\le B$. Its entries are integers at most $2^h$. By (4), the real column $Z$, plus a fixed linear combination of the columns of $V$ with coefficients $X,X2^{-b_1},\ldots,X2^{-b_B}$, consists of integer multiples of $2^G$.

**The determinant step.** Choose $\rho$ independent columns spanning the columns of $V$. Every square minor of order $\rho+1$ formed by these columns and $Z$ is an integer multiple of $2^G$, by adding that linear combination to the last column. Its magnitude is at most
$$
 (B+2)!\,2^{h(B+1)}(2LM+1)<2^G.
$$
The strict bound follows from $h(B+1)\le G/3$, $B\log B=O(\log L)$ and $\log(LM)=o(G)$. Thus $Z$ lies in the column span of $V$. This also holds if the independent columns already span the entire row-coordinate space.

Refine the group by recording the set of exact distances among the $D_{r,j}$ at most
$$
 U=\lceil\log(64 LB)\rceil.
$$
Their contribution to $Z_r$ has the form $\alpha(J_r-X)+\beta$ with fixed $\alpha\ge0$ and $\beta$. The remaining terms of the sum contribute at most $LM2^{-U}\le G/64$, and the carry contributes at most 1. Therefore $J_r-X$ is within $G/16$ of a fixed linear combination of the columns of $V$, for all sufficiently large $L$. This uses the constant column and division by $1+\alpha\ge1$.

The $J_r$ under consideration are separated by at least $G$ since each outgoing gap is at least $G$. Divide by $G$. The approximating linear combination gives points separated by at least $1/2$ in $[-2LB,2LB]$, each a sum of $B+1$ terms as in (3). The number of groups before applying (3) is at most
$$
 (1+BM/h)^B (1+U)^B.
$$
Since $BM/h=O(B^3)$ and $U=O(\log L)$, the logarithm of the total number of remaining indices is $O(B\log\log L)$ with an absolute constant. Choose $\eta$ small enough to make this number at most $\sqrt L$. Their gaps contribute at most $M\sqrt L$. All other gaps outside the set under consideration are below $G$. Adding the bounds gives
$$
 \sum_{i=1}^L g_i\ll LG+BM+LM/B+M\sqrt L\ll LM/B,
$$
as required.

## 4. Longer lists

Assume $\log L>\sqrt M$. In the finite word, skip the terminal index $H$ instead of taking it and continue strictly afterwards. This is possible since $2r_{H-1}=H$. We obtain an infinite strict path with integer remainders $1\le r_i\le i+1$. Choose as the digit being counted either the ones for $L=k$ or the zeros for $L=o+1$. Its count in the $s$-digit window through $H$ is at most $L$. If $s<L$ the result follows at once, so take $s\ge L$.

Use the elementary rational approximation and multiplicity arguments of [the frequency note, Sections 1–2](empirical.md) with upper index $H$, window size $s$ and approximation parameter $R=H^2$. They require only the strict integer bounds, the binary tail identity, and [the rational separation bound](endpoints.md). In detail each starting position is assigned a reduced fraction $a/q$ within $1/(qR)$ of its binary tail with $q\le R$. For large $H$ the separation bound forces $q>(\log H)/2$. In each group $Q\le q<2Q$ for powers of two $Q$, every assigned prefix of length $j=2\log Q$ occurs at most $676(1+s/Q)$ times. These finite estimates have no dependence on a fixed lower bound for $\log s/\log H$.

Put $\gamma=(\log s)/(16M)$. For any choice of at most $2^{\gamma j}$ marked words of each length $j$, the proportion of positions assigned a marked word is at most
$$
 676\sum_{Q\gg\log H,\ Q\le R}
   (Q^{2\gamma-1}+Q^{2\gamma}/s)=o(1),
$$
summing over powers of two. Indeed $2\gamma\le1/8$ and $R^{2\gamma}\le s^{1/4}$, and the number of terms is $O(M)$ while $s\ge 2^{\sqrt M}$.

Mark words with fewer than $\rho j$ occurrences of the digit being counted, for $\rho=\gamma/(16\log(2/\gamma))$. The binary entropy bound gives at most $2^{\gamma j}$ such words since $-\rho\log\rho-(1-\rho)\log(1-\rho)\le\rho\log(e/\rho)\le\gamma$. The counting inequality follows by assigning probability $\rho$ to the counted digit, under which each marked word has probability at least $2^{-\gamma j}$.

Tile the window from left to right with assigned unmarked words, skipping one position when its word is marked. Stop when fewer than $4M$ digits remain. Every assigned length is at most $4M$, so the used words cover $s-o(s)$ digits. Hence $L\ge(1-o(1))\rho s$. Finally $\gamma\ge (\log L)/(16M)$ and $\log(2/\gamma)=O(\log\log L)$ since $M<(\log L)^2$. This gives (1).

## 5. Scope

This argument addresses the density of digits inside long exact words. The determinant step forces a linear dependence among rows that already satisfy the carry equations. It does not construct such rows at the prescribed start or guarantee an endpoint. Neither this bound nor the finite computation in [the synchronization note](synchronization.md) settles the all-start claim.
