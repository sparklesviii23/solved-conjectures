# A lower bound on the complexity of an infinite orbit

## Statement

Let $b_j$ be the greedy subtraction digits, so $r_j=2r_{j-1}-jb_j$, with $r_n=n$ for $n\ge2$. Suppose the orbit never reaches zero. This applies in particular to every path that evades the [two-state stopping rule](proof.md). Write $p(L)$ for the number of different length-$L$ binary strings occurring in the infinite sequence of subtraction digits.

For every positive integer $L$,
$$
 p(L)\ge 2^{L/2}.
$$
Equivalently, the factor entropy $\lim_{L\to\infty} L^{-1}\log_2 p(L)$ is at least half a bit per digit. The limit exists and equals the infimum because $p(u+v)\le p(u)p(v)$. Explicitly, if some $m$ violates the bound, write $L=tm+s$ with $0\le s<m$ to get $p(L)\le p(m)^t 2^s$. There would then be an $\alpha<1/2$ and a constant $C$ such that $p(L)\le C2^{\alpha L}$ for all $L$. We rule this out below.

This eliminates every word of subexponential factor complexity and many aperiodic words of exponential complexity. It does not exclude higher-complexity words.

## Rational slopes on a finite sample

Take $K=\lfloor 2^{L/2}/16\rfloor$ with $L$ sufficiently large that $K\ge\max(n,L)$. Use the $K$ starting positions $a=n,\ldots,n+K-1$. The word at $a$ is $b_{a+1}\cdots b_{a+L}$, with associated binary fraction $B_a=\sum_{i=1}^L b_{a+i}2^{-i}$. Call a position repeated when its word also occurs at some other position of the sample.

**A slope for each repeated word.** When two positions $a<c$ share a word, define $h=c-a$ and $A=(r_c-r_a)/h$. Subtracting the recurrences over $L$ steps gives
$$
 h(A-B_a)=2^{-L}(r_{c+L}-r_{a+L}).
$$
Hence $|h(A-B_a)|\le 3K2^{-L}$. For any two pairs with that word and gaps $h,h'$, the integer $hh'(A-A')$ has absolute value at most $6K^2 2^{-L}<1$. Thus all pairs for that word have exactly the same slope, written $A_a$ at each occurrence.

No sampled word is constant. A string of $t=\lceil\log_2(4K)\rceil\le L$ zeros doubles $r_a\ge1$ throughout, contradicting $r_{a+t}\le3K$. For ones the same argument applies to the positive complement $a+2-r_a$, whose terminal value is at most $3K+2<4K$. In particular $B_a$ and $1-B_a$ are both at least $2^{-t}\ge1/(8K)$. The slope estimate now yields $0<A_a<1$.

**Consecutive repeated positions.** If $a,a+1$ are both repeated, choose witnessing gaps $h,h'$ respectively. The relation $B_{a+1}=2B_a-b_{a+1}+2^{-L}b_{a+L+1}$ gives
$$
 |hh'(A_{a+1}-2A_a+b_{a+1})|\le 10K^2 2^{-L}<1.
$$
Again the expression inside the absolute value is an integer. Therefore $A_{a+1}=2A_a-b_{a+1}$. On every consecutive run of repeated positions the slopes follow ordinary doubling modulo one.

## Counting positions with a repeated continuation

Call a position $a$ good if $a,a+1,\ldots,a+L$ are all repeated positions in the sample. At most $L+(L+1)p(L)$ positions fail this test, because there are at most $p(L)$ singleton positions. Under the assumed bound $p(L)\le C2^{\alpha L}$ with $\alpha<1/2$, the number of good positions is therefore $K-o(K)$.

At a good position the recurrence for slopes gives
$$
 A_a=B_a+2^{-L}A_{a+L}.
$$
Thus the actual word is the first $L$ binary digits of $A_a$. Write $A_a=u/q$ in lowest terms, so $2\le q<K$. Two good positions with the same slope have the same word. Since every pair of occurrences of that word gives exactly this slope, their distance is a multiple of $q$. Each slope can therefore occur at most $1+K/q$ times among the good positions.

**Bounded denominators disappear.** Fix any positive integer $Q_0$. Suppose $q<Q_0$ and write $q=2^v w$ with $w$ odd. After $v$ doublings the denominator is $w$. The case $w=1$ is impossible since all slopes lie strictly between zero and one. For $w>1$ the slope at $a+v$ has doubling period $d\le w-1$, because multiplication by two permutes the nonzero residues modulo $w$. Take $L$ sufficiently large that $v+d<L$. From $a+v$ onward in this run we have $A_{j+d}=A_j$ whenever both sides occur, and hence $b_{j+d+1}=b_{j+1}$ whenever both digits occur within the same $L$ steps.

For $a+v\le j\le a+L-d$ put $D_j=r_{j+d}-r_j-dA_j$. At each step before the last index the equal digits and the slope recurrence give $D_{j+1}=2D_j$. Since $0<d<w$, the number $dA_{a+v}$ is nonintegral and $|D_{a+v}|\ge 1/w$. Consequently
$$
 2^{L-v-d}/w\le |D_{a+L-d}|\le 2K+d.
$$
This is impossible for all sufficiently large $L$, uniformly over the finitely many $q<Q_0$, since $K\le 2^{L/2}/16$.

**The other denominators give too few positions.** Choose $Q_0$ to be a sufficiently large power of two, fixed independently of $L$. Group the remaining denominators into dyadic intervals $Q\le q<2Q$ with $Q_0\le Q\le K$. Distinct slopes in such a group differ by more than $1/(4Q^2)$. Put $j=2\log_2 Q+2\le L$. Distinct slopes must therefore have distinct first $j$ binary digits. Because these digits occur in the orbit, the number of slopes in this group is at most $p(j)\le C2^{2\alpha}Q^{2\alpha}$. Including all occurrences, the total number of good positions is at most
$$
 2C2^{2\alpha}K\sum_{Q=Q_0,2Q_0,4Q_0,\ldots} Q^{2\alpha-1}.
$$
This convergent geometric tail can be made smaller than $K/2$ after including the prefactor, by the initial choice of $Q_0$. This contradicts the lower bound $K-o(K)$ and proves the theorem. $\square$

## What this leaves open

The proof concerns the number of different words, not the running time of an algorithm that produces the sequence. A computable digit sequence can contain all binary words. The sparse set of exceptional starting integers in [the descent theorem](termination.md) bounds the number of simultaneous states at a checkpoint. It gives no corresponding bound here on the number of words at different positions along a single path.
