# Counting nonzero Delannoy residues at every prime power

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/number-theory/bucharest-numtheory-20-dumitru-2026/report) · Proposed proof

## Abstract

Let $N_{p^e}(r)$ count the Delannoy entries nonzero modulo $p^e$ in the square of side $p^r$. For odd $p$ the proposed eventual formula is $c^rP_{p,e}(r)$, where $c$ counts nonzero entries in the first square modulo $p$. The polynomial has rational coefficients and degree exactly $e-1$. A decomposition into digit intervals gives the upper bound on the degree. Separated contributions give the matching lower bound. The prime two has constant multiplier.

## Introduction

### The problem

Delannoy numbers count paths that can move horizontally, vertically or diagonally. This paper counts which entries remain nonzero after division by a prime power. The eventual counting factor has degree one less than the exponent for odd primes and is constant for powers of two.

### Method

Only a bounded number of contributions divisible by $p$ is compatible with a nonzero product modulo $p^e$. The number of positions available for separated digit blocks determines the polynomial degree.

## Statement of the problem

[Dumitru and Prunescu, §13, p. 46](https://arxiv.org/abs/2611.17358), reporting Laurberg's Eq. (10.49). For every odd prime $p$ and integer $e\ge1$ there is a rational polynomial $P_{p,e}$ of **exact degree $e-1$** such that, for all sufficiently large $r$,
$$N_{p^e}(r)=c^r P_{p,e}(r),\qquad
c=\#\{0\le i,j<p:p\nmid D_{i,j}\}.$$
Here $N$ counts nonzero residues in $0\le m,n<p^r$. For $p=2$ the answer is always $4^r$, since the boundary consists of ones and the recurrence adds three odd numbers at each step. The proof below allows cancellation within arbitrarily long digit strings. It replaces the existing separate finite automata for particular moduli.

## A factorization by intervals

Write a word $w$ in digit pairs $(a_i,b_i)$ in base $p$, least significant first, and let $F(w)=D_{m,n}$ at the encoded pair. Leading zeros are allowed, and $F(\varnothing)=1$. By coefficient extraction,
$$ F(w)=\operatorname{CT}\prod_{i=0}^{|w|-1} L_i(x)^{p^i},
\qquad L_i(x)=(1+x)^{a_i}(1+2/x)^{b_i}.$$
Indeed this gives $\sum_k2^k\binom mk\binom nk$, whose bivariate generating series is $1/(1-X-Y-XY)$.

This paper gives the digit-dependent version of the ghost term argument of [Mellit and Vlasenko](https://arxiv.org/abs/1306.5811). There are integers $C(v)$ for nonempty words such that
$$F(w)=\sum_{w=v_1\cdots v_k}\prod_j C(v_j),
\qquad p^{|v|-1}\mid C(v),\qquad C(d)=F(d)\ \text{for a digit }d.$$
The sum is over ordered cuts into nonempty intervals. To see this, put $R_0(L)=L$ and
$$R_s(L)=L(x)^{p^s}-L(x^p)^{p^{s-1}}\quad(s\ge1).$$
The latter is divisible coefficientwise by $p^s$ by Frobenius modulo $p$ and the binomial theorem applied successively to $p$th powers. Expand each factor by telescoping into terms $R_{s_i}(L_i)(x^{p^{i-s_i}})$ for $0\le s_i\le i$. Mark the $s_i$ cuts between positions $i-s_i$ and $i$. At any unmarked cut just before position $j$, the right product has exponents divisible by $p^j$ and the left product has absolute exponents at most $(p-1)\sum_{i<j}p^i=p^j-1$. Thus constant terms multiply across the cut. In the right block one can divide all exponents by $p^j$ without changing its constant term. Cutting at every unmarked cut gives independent choices of tuples covering every internal cut of each block. Their summed constant term defines $C$ for that block. Covering its cuts requires $\sum s_i\ge |v|-1$, proving the assertion.

Call a digit good when $p\nmid F(d)$, bad otherwise. Modulo $p$ only the singleton decomposition remains. In particular every all-good word is a unit and $N_p(r)=c^r$. Also, a block containing $b$ bad digits has valuation at least $b/2$ if its length is at least two, and a bad singleton costs at least one. Thus $p^e\nmid F(w)$ implies at most $2(e-1)$ bad digits.

## A separation identity

For arbitrary words $A,W,B$,
$$F(AWB)F(W)-F(AW)F(WB)\equiv0\pmod{p^{|W|+1}}.$$
When $A$ or $B$ is empty this is exact. Otherwise align the two decomposed intervals in each product by the common word $W$. At the $|W|+1$ boundaries from the beginning to the end of $W$, count an interval endpoint as a cut. If both decompositions cut at any such boundary, exchange the suffixes at the first one. This preserves weight and gives an involution pairing opposite signs, including empty suffixes. When there is no such boundary, each of these $|W|+1$ boundaries lies inside a block of at least one decomposition. Each internal boundary costs one factor of $p$ by the block estimate, as required.

Put $h=e-1$ and assume $h\ge1$. Write $\nu(w)=\min(e,v_p F(w))$. For a good word $W$ of length at least $h$, the identity gives
$$\nu(AWB)=\min(e,\nu(AW)+\nu(WB)).$$
In particular, extending a good suffix or prefix beyond length $h$ by further good digits does not change the valuation.

## Counting the words

In a word containing bad digits, group successive bad digits together when separated by fewer than $2h$ good digits. A group runs from its first to its last bad digit. For each intervening good run of length at least $2h$, retain its first and last $h$ digits and erase its middle, which may be empty. At each outer end, retain up to $h$ good digits nearest a group. The separation identity across the entire intervening run, followed by the extension observation, shows that $\nu$ is the capped sum of the valuations of the groups with their retained margins. This follows by splitting off the first group and iterating. Each group costs at least one by reduction modulo $p$. Hence an accepted word has at most $h$ groups.

There are only finitely many retained patterns, since there are at most $2h$ bad digits and the short intervening runs have bounded length. For a fixed accepted pattern with $k$ groups, mark the outer margins of length $h$ as extensible, those shorter as fixed. There are $j=k-1+$ (number of extensible outer margins) free runs. If the retained length is $s$ and $j>0$, exactly
$$c^{r-s}\binom{r-s+j-1}{j-1}$$
words of length $r\ge s$ realize it. Every removed digit can be any good digit. The grouping and retention rules are unique. Patterns with $j=0$ contribute only at $r=s$. Add the $c^r$ all-good words. After division by $c^r$ this is eventually a polynomial of degree at most $h$ since $j\le h+1$. For example $r>4h^2+2h$ suffices by counting retained digits.

## Exact degree, including possible cancellation

Let $t=(p-1)/2$ and $b=(1,t)$, so $D_{1,t}=p$. There is a good digit $a$ among $(0,0),(1,0)$ with $v_p F(ab)=1$. Both products are divisible by $p$, and their difference is
$$D_{p+1,pt}-D_{p,pt}=\sum_{k\ge1}2^k\binom p{k-1}\binom{pt}k
 \equiv 2pt+2pt+4pt(t-1)=4pt^2\equiv p\pmod{p^2}.$$
Indeed only $k=1,p,p+1$ can contribute. Use $\binom{pt}p\equiv t\bmod p$ and $\binom{pt}{p+1}=\binom{pt}p\,p(t-1)/(p+1)$. Choose the digit giving valuation one. Adding zero digits on the high side changes nothing. Adding good digits on the low side preserves valuation one by the separation identity at precision $p^2$ with overlap $a$. Thus a singleton bad group with both margins of length $h$ can have valuation exactly one. Use $h$ such groups with disjoint margins. Their sum is $h<e$, and the pattern has $h+1$ free runs, so contributes a positive leading coefficient in degree $h$. Other patterns of that degree have positive leading coefficients as well. This proves equality of degrees. For $e=1$ the multiplier is 1.

## Verification and limitations

[check.py](check.py) independently evaluates the recurrence for small squares, verifies the overlap identity on short words, and checks the valuation-one argument for small primes. Run `python3 -I check.py` here and compare [check.log](check.log). The proof carries the unbounded quantifiers. Counting just bad digits would miss cancellations and adjacent pairs that cost only one. A further problem is to optimize the sufficient onset and compute the leading coefficient directly from single-group patterns.

## References and supporting material

Bogdan Dumitru, Mihai Prunescu, *Automatic $n$-dimensional recurrences over finite $p$-groups with negative predecessor coordinates* (2026), [arXiv:2611.17358](https://arxiv.org/abs/2611.17358).

[Problem statement](../problem.md) · [Earlier material](../paper.pdf)

[check.log](check.log) · [check.py](check.py)
