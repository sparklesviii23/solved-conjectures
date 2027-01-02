# Two representations with a common last term for ten billion starts

**Finite, computer-assisted theorem.** Set
$$
 K=10{,}000{,}000{,}000,\qquad H=353{,}617{,}531{,}486.
$$
For each $1\le n\le K$, there are at least two distinct finite subsets $S$ of $(n,H]\cap\mathbb Z$, each containing $H$ and at least one other integer, such that
$$
 \sum_{j\in S}j2^{-j}=n2^{-n}.
$$
More generally, every $a/2^K$ strictly between 0 and 2, with $a$ integral, has at least two finite representations by distinct positive indices with maximum $H$.

This proof uses exhaustive integer calculations. The general implication from a successful folded test to a finite representation is checked in [Lean](Sync261.lean). The large computations and the multiplicity argument are separate from that formal proof.

## 1. Reduction

Write $r_k$ for $2^k$ times the remaining amount. At $j=k+1$, choosing digit $b_j$ changes it to $r_j=2r_k-jb_j$. A remainder is strict if $0<r_k<k+2$. From $r_n=n$ for a diagonal start, or $r_0=a/2^K$ for a general dyadic, take digit 1 precisely if $2r_k>j$. This preserves strictness and gives an integer $r_K\in[1,K+1]$.

For strict integer remainders define
$$
 d_k=\min(r_k,k+2-r_k),\qquad h_k=k+2-2d_k.
$$
The strict continuations satisfy
$$
 d_j=\min(2d_k,j+2-2d_k),\qquad h_j=|2h_k-j|. \tag{1}
$$
Indeed, the smaller orientation can skip and the larger can take. With a strict integer input both choices are possible precisely at $2r_k=k+2$, when $h_k=0$. The two new remainders are 1 and $j+1$. From complementary remainders taking complementary digits preserves complementarity. This proves (1) and explains why prefixes can be grouped by their $d_k$ without losing information about future $h$.

Suppose **every** $d_K$ leads to two levels $U<V<H-1$ with $h_U=h_V=0$, then to $h_{H-1}=1$. At $U$ choose each of the two digits separately at the next step. Extend the two prefixes strictly up to $V$. Both must arrive at the midpoint. From each of them choose both orientations and follow complementary digits to $H-1$. Of the final two remainders $H/2$ and $H/2+1$ one may take $H$ and finish exactly from $H/2$. This gives two representations distinguished by the digit at $U+1$. For the diagonal targets $H2^{-H}<n2^{-n}$, so each uses at least two terms.

## 2. Exhaustive reduction of the initial states

[reach.cpp](reach.cpp) uses $t=22$, $N=2^t$, $k=K+t$. For any strict trajectory from $K$, unrolling gives
$$
 r_k=2^t r_K+\sum_{i=0}^{t-1}(i-k)2^i b_{k-i}.
$$
The complement $k+2-r_k$ obeys the same identity with complementary digits and initial value $K+2-r_K$. Thus $d_k$ belongs to the interval $[1,(k+2)/2]$ and its residue modulo $N$ lies in the set of all subset sums of $(i-k)2^i\bmod N$. The program enumerates these residues by doubling the list at each digit and removing repetitions at the end. There are 660,352 distinct residues. It retains **all** representatives in the interval. Any extra states only strengthen the test.

The program repeatedly applies (1) in batches and stores distinct results at the same level. At each even level used for packing, every output $d$ is even by (1). The bit indexed by $d/2$ therefore identifies $d$ uniquely, with word index $\lfloor d/128\rfloor$ at most $\lfloor(k+2)/256\rfloor$ when the current level is $k$. Later batches use sorting and exact equality. All recurrence operations use unsigned 64-bit integers. Before each subtraction we have $2d_k\le k+2<j+2$, and the largest level is below $2^{40}$. The suffix offsets are reduced modulo $N$ before a shift by at most 21 bits.

| Level | Calculation |
|---:|:---|
| 10,000,000,086 | 213,417,666 distances |
| 10,000,004,012 | 4,932,968 distances |
| 13,591,360,344 | 7 distances |
| 19,776,303,960 | 3 distances |
| 38,394,442,584 | Just $d=17{,}800{,}758{,}882$ |
| 68,719,476,736 | $h=17{,}155{,}532{,}146$ |

The merger could occur earlier than its recorded checkpoint because the tests are batched. See [the reduction log](reach10b.txt).

## 3. Checking the common trajectory

From $J=68{,}719{,}476{,}736$ and $h_J=17{,}155{,}532{,}146$, [orbit_probe.cpp](orbit_probe.cpp) advances the absolute recurrence in (1). Separately [check_tail.cpp](check_tail.cpp) begins with $r_J=(J+2-h_J)/2$ and follows the positive remainder rule, using no absolute values or folding. A single orientation suffices to check these absolute states by (1).

| Level | $h$ | Strict remainder in the second calculation |
|---:|---:|---:|
| $U=129{,}465{,}909{,}326$ | 0 | 64,732,954,664 |
| $V=212{,}089{,}391{,}806$ | 0 | 106,044,695,904 |
| $H-1=353{,}617{,}531{,}485$ | 1 | 176,808,765,743 |

The two [absolute](orbit_tail.tsv) and [signed](tail10b.txt) computations agree. The second uses $2r_{H-1}=H$. These are exactly the conditions in Section 1.

## 4. Reproduction

Run in this directory on a 64-bit system. These loops take time. Check success of each program as well as equality of the logs.

```sh
set -e
clang++ -O3 -std=c++17 -Wall -Wextra reach.cpp -o /tmp/erdos261_reach
clang++ -O3 -std=c++17 -Wall -Wextra check_tail.cpp -o /tmp/erdos261_tail
clang++ -O3 -std=c++17 -Wall -Wextra orbit_probe.cpp -o /tmp/erdos261_probe
/tmp/erdos261_reach 10000000000 68719476736 17155532146 > /tmp/261_reach.txt
cmp /tmp/261_reach.txt reach10b.txt
/tmp/erdos261_tail > /tmp/261_tail.txt
cmp /tmp/261_tail.txt tail10b.txt
/tmp/erdos261_probe 68719476736 17155532146 549755813888 > /tmp/261_orbit.tsv
cmp /tmp/261_orbit.tsv orbit_tail.tsv
```

The computation checks one value of $K$. For the full problem it would suffice to find an unbounded sequence of $K$ with such certificates, even with just one midpoint visit per initial state before the final unit. The current proof gives no such sequence. [A smaller computation](synchronization.md) starts directly with every distance and permits different midpoint times.
