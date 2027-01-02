# A frequency restriction on an infinite orbit of Erdős 261(ii)

**Result.** Suppose a greedy orbit never reaches zero. Use a fixed nonnegative memory length $d$, or even a memory $d=o(\log\log K)$ growing with the right endpoint $K$. Use the actual frequencies of the preceding $d$ digits to predict each next digit, with a separate frequency table for each length-$d$ context. The lower limit of the empirical conditional entropy is at least **one half bit per digit**. This holds on prefixes and on intervals whose lengths are at least a fixed positive fraction of their right endpoints. There is also a local version. For $0<\beta\le1$, any sequence of windows of length $H\ge\eta K^\beta$ ending at index $K\to\infty$, with $\eta>0$ fixed, has lower limiting empirical conditional entropy at least $\beta/2$.

In particular, this applies to any orbit surviving the [exact stopping rule](proof.md). The theorem controls frequencies, so it is stronger than only counting the [distinct words](complexity.md). All logarithms below are to base two.

## 1. Integer constraints on a binary tail

The recurrence is $r_n=n$, $r_j=2r_{j-1}-jb_j$, with $b_j\in\{0,1\}$ chosen so $0\le r_j<j$. Assume $r_j>0$ for all $j$. For $k\ge n$ set
$$
 x_k=\sum_{i\ge1} b_{k+i}2^{-i},\qquad
 F(x_k)=\sum_{i\ge1} i b_{k+i}2^{-i}.
$$
Unrolling the recurrence yields
$$
 r_k=k x_k+F(x_k),\qquad 0\le F(x_k)\le2.
$$
No tail is all zeros or all ones, since either $r_k$ or $k+2-r_k$ would double forever. Thus these are unambiguous binary expansions.

Fix $\beta,\eta$ as above. In a window of digits $b_{s+1},\ldots,b_K$ with $s\ge n$ and $H=K-s\ge\eta K^\beta$, use the starting positions $s\le k<K$. Choose $0<\varepsilon<\beta/2$, put $\gamma=\beta/2-\varepsilon$, and fix $0<\delta<1$ so small that $2\gamma(1+\delta)<\beta$. Write $R=\lceil K^{1+\delta}\rceil$. Assign to each $k$ a reduced fraction $A=u/q$ with $0\le u\le q\le R$, $q\ge1$ and
$$
 |x_k-A|\le 1/(Rq).
$$
Such a choice exists by placing the $R+1$ fractional parts of $0,x_k,\ldots,Rx_k$ in $R$ equal intervals and subtracting two in one interval. Reduction can only improve the bound.

**Multiplicity for a fixed fraction.** Put $m=\lfloor\log R\rfloor$. The interval of width $2/(Rq)$ around $A$ meets at most four binary cells of width $2^{-m}$. In one such cell write $B$ for the common first $m$ bits interpreted as a binary fraction, and $U$ for their weighted sum with weights $i2^{-i}$. Then
$$
 F(x_k)=U+m(x_k-B)+2^{-m} F(x_{k+m}).
$$
For each assigned position in this cell,
$$
 |(r_k-kA)-(U+m(A-B))|
 \le (K+m)/(Rq)+2^{1-m}\le6/q.
$$
The quantity $q r_k-ku$ is integral, so it takes at most 13 values per cell. Each value fixes $k$ modulo $q$ because the fraction is reduced. Thus at most $52(1+H/q)$ positions have this fraction.

**A lower bound on every assigned denominator.** For $q\le (\delta/2)\log K$, the [rational separation estimate (3)](endpoints.md) gives, uniformly in $k\le K$ and for sufficiently large $K$,
$$
 |x_k-u/q|\ge\frac{1}{32 q K\,2^q}>\frac{1}{Rq}.
$$
Indeed, the odd part of $q$ and the exponent of two in $q$ are both at most $q$, and the relevant multiplicative order is less than $q$ when the odd part exceeds one. Also $2^q\le K^{\delta/2}$. The contradiction shows that $q>(\delta/2)\log K$ everywhere.

## 2. A prefix length chosen at each position

For the power of two $Q$ with $Q\le q<2Q$, assign the prefix of length $j=2\log Q$ beginning at $b_{k+1}$. In particular $2\log\log K-O_\delta(1)\le j\le 2\log R$. Each fixed word of this length occurs at **at most $676(1+H/Q)$ assigned positions in this group**. Indeed the word confines $x_k$ to an interval of width $1/Q^2$. All its assigned fractions lie in an interval of width at most $3/Q^2$, since $R\ge Q$. Distinct reduced fractions in the group differ by more than $1/(4Q^2)$, so there are at most 13 of them. Apply the multiplicity estimate above.

Suppose for each length $j$ some words are called cheap, at most $2^{\gamma j}$ of them. Let $Q_0$ be the largest power of two at most $(\delta/4)\log K$. The fraction of positions assigned cheap words is at most
$$
 676\sum_{Q=Q_0,2Q_0,\ldots,\ Q\le R}
 \left(Q^{2\gamma-1}+Q^{2\gamma}/H\right).
$$
The sum of the first terms tends to zero since $2\gamma<1$ and $Q_0\to\infty$. The sum of the second terms is $O_\gamma(R^{2\gamma}/H)=o(1)$ by the choice of $\delta$. Thus only $o(H)$ positions are assigned cheap words, uniformly over all choices of the cheap sets.

## 3. From assigned words to observations on a whole interval

Choose a table $P(e\mid v)$ giving probabilities of the next digit $e$ for each length-$d$ context $v$. The table may depend on the entire sample. For a word of length $j\ge d$ give its first $d$ digits cost $d$ in total, then charge $-\log P(e\mid v)$ for each digit using the previous $d$ digits in the word. Zero probability gives infinite cost. The probabilities $2^{-\mathrm{cost}}$ sum to one over length-$j$ words, so words of cost below $\gamma j$ qualify as cheap.

The lower bound $J=2\log Q_0$ on assigned lengths satisfies $d/J\to0$. Tile the interval from left to right. At the next position $k$, use its assigned word if its length is at least $J$ and it is not cheap. Otherwise skip one digit. If fewer than $2\log R$ digits remain, leave the rest uncovered. The assigned lengths never exceed $2\log R$. The uncovered total is $o(H)+O(\log K)$, as each skip is charged to a distinct discarded position. Each used tile of length $j$ contributes at least $\gamma j-d$ to the sum of prediction costs over the whole interval, ignoring the first $d$ digits of each tile. Ignored costs are nonnegative. There are at most $(K-s)/J$ tiles.

Choose the table of empirical transition frequencies within the interval, ignoring the first $d$ digits. Unobserved contexts may be assigned arbitrary probabilities. If $N(v,e)$ counts transitions and $N(v)=\sum_eN(v,e)$, the empirical conditional entropy is
$$
 H_d=\frac{1}{K-s-d}\sum_{v,e:N(v,e)>0} N(v,e)\log\frac{N(v)}{N(v,e)}.
$$
Its numerator is precisely the total prediction cost after the first $d$ digits. The tiling proves
$$
 \liminf H_d\ge \beta/2-\varepsilon.
$$
Here the total overhead divided by $H$ is at most $d/J=o(1)$. Let $\varepsilon$ tend to zero. This proves the local claim. Take $\beta=1$ for the half-bit bound. $\square$

## 4. Consequences and the missing step

For $\beta=1$, this gives the following restrictions.

* Any limit of the empirical block frequencies is shift invariant, since shifting the sample changes the counts only at its ends. By continuity its conditional entropy for every finite memory is at least $1/2$, and hence its entropy rate is at least $1/2$.
* For $d=0$ the lower and upper limiting proportions of ones are between $0.11002786\ldots$ and $0.88997213\ldots$, the roots of $-x\log x-(1-x)\log(1-x)=1/2$. The same bounds hold for the frequency of changes between consecutive digits, by using $d=1$ and the fact that conditioning on the previous digit cannot increase the entropy of the change indicator.
* This rules out aperiodic sequences even when they contain every finite word, if they have an empirical limit with entropy below $1/2$. A computable sequence can have high empirical entropy. Neither computability nor the sparsity of exceptional starting values supplies a contradictory upper bound.

## 5. Checking the finite inequalities

Run `python3 check_empirical.py` from this directory. For the finite checks the script sets $R=K$ and $R=2K$. It chooses rational approximations by continued fractions and checks the approximation at both endpoints of each finite binary interval. It checks the integer multiplicity and spacing bounds in Sections 1 and 2 over four trajectory segments. It uses the weaker multiplicity caps with $K$ in place of $H$ and includes the position $K$. It does not test the asymptotic denominator lower bound or the limiting argument.

## 6. Why entropy alone cannot force a stop

A stop at a large step $k$ needs $2r_{k-1}=k$ or $k+2$. In the second case the flag must also be set. In either case, even continuing the ordinary greedy recurrence formally, $b_k=1$ and $r_k$ is 0 or 2. Thus $b_{k+1},\ldots,b_{k+t}$ must all be zero whenever $2^{t+1}<k$. This is a restriction on patterns with lengths growing with the step.

For comparison, take independent fair choices of the pairs 01 and 10 and randomize the initial phase between the two alignments. This stationary binary process has entropy rate $1/2$. Conditional on the phase, a length-$L$ sample contains at least $\lfloor(L-1)/2\rfloor$ independent complete pairs and touches at most $L/2+1$ pairs. Forgetting the phase costs at most one more bit. Yet three consecutive zeros never occur. This process is only an example about entropy, not a proposed orbit. It explains why one cannot deduce a hit just from a lower bound of $1/2$ on the entropy rate. The constraint $r_k=kx_k+F(x_k)\in\mathbb Z$ or another property of the recurrence would need to do more work.
