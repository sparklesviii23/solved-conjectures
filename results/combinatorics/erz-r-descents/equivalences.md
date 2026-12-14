# Equivalence classes for fixed drop thresholds r ≥ 2

Fix an integer \(r\ge2\). Score every adjacent drop strictly greater than \(r\), and let \(t\) mark the number scored. Among the 21 sets of one or two distinct classical patterns of length three, two have the same distribution at all lengths exactly when the sets coincide or are reverse-complements of one another. There are four singleton and nine pair classes. Distributions at lengths through \(r+3\) distinguish the classes, and this limit is sharp. The \(r=1\) problem has extra equivalences; see [Elizalde–Rivera–Zhuang](https://arxiv.org/html/2408.15111v2#S1.SS2). No priority claim is made.

Reverse-complement preserves adjacent drop sizes. Length three separates singleton bases from pair bases by total counts (5 against 4). Among the nine remaining pair representatives, length four separates six exponential classes (8 avoiders each), two quadratic classes (7 each), and \(\{123,321\}\) (4). These counts follow from the [pair descriptions](all-pairs.md).

## Pairs

The two quadratic classes \(\{123,231\},\{132,321\}\) have respectively 1 and \(r+1\) qualifying permutations at length \(r+2\), by their interval formulas. For the six exponential classes the fingerprint is as follows. \(A\) is the coefficient of \(t\) at length \(r+2\); \(B\) is the pair of coefficients of \(t,t^2\) at length \(r+3\).

| Representative | A | B |
| --- | ---: | ---: |
| 123, 132 | 2 | (7, 0) |
| 132, 213 | \(r+1\) | \((3r+2,1)\) |
| 213, 231 | \(2^{r-1}\) | \((2^{r+1},0)\) |
| 213, 312 | 1 | (4, 0) |
| 231, 312 | 0 | (0, 0) |
| 231, 321 | 1 | (3, 0) |

For the first class, the boundary rule is \(a+\mathbf1_{b\ge2}>r\). At the shorter length this gives \((r+1,1),(r,2)\); at the longer length there are respectively three, one, and three choices with \(a=r+1,r+2,r\). For the second class, the boundary rule is \(a+b\ge r+2\). At length \(r+2\) the composition has exactly two parts; at the longer length count \(r+2\) ways to fill the composition by the marked pair and \(2(r+1)\) ways to leave a singleton on either side, with only \((1,r+1,1)\) counted twice. Subtract twice for the one two-drop case to obtain the one-drop count. The third row is the maximum/minimum binary-word formula with effective length 2 or 3. In the fourth row the permissible marked gap lists are \((r+1)\) at the shorter length, and at the longer length also \((r+2),(1,r+1),(r+1,1)\). The fifth row has drops of size 1 only. In the last row mark a composition part of size at least \(r+2\), which gives the displayed counts.

The only ties in \(A\) are the two classes with \(A=1\), the tie at \(r=2\) for the first and third rows, and that at \(r=3\) for the second and third rows. Their \(B\)'s differ. Sharpness follows because \(\{213,312\}\) and \(\{231,321\}\) have identical distributions through \(r+2\): no marked drops at lengths up to \(r+1\), exactly one permutation with a mark at length \(r+2\), and the same total at every length.

## Singletons

At length \(r+2\) a mark can only be the adjacent pair \(n,1\). The coefficients of \(t\) for \(123,321,132,231\) are \(2^r,2^r,\sum_{j=0}^r C_j,C_r\), respectively, with \(C_j\) Catalan. For \(123\) and \(321\), freely choose which middle values go before the pair; both sides then decrease or increase, respectively, and the separated extremes cause no forbidden triple. For \(132\) the split at the maximum gives an arbitrary left avoider and a right side starting at 1 whose other entries must increase. For \(231\) that split forces an empty left side and an arbitrary avoider after the 1. The Catalan ratio \(C_{r+1}/C_r>2\) for \(r>1\), together with \(C_4=14,C_5=42\), excludes equality \(C_r=2^r\) (check \(r=2,3\) directly). For \(r\ge3\), \(\sum_{j\le r}C_j>2^r\) by the same ratio and \(C_{r+1}>\sum_{j\le r}C_j\), which follows by induction from \(C_3=5>\sum_{j\le2}C_j=4\).

At the longer length \(n=r+3\) the possible marked pairs are \((n,1),(n,2),(n-1,1)\). For \(123\) and \(321\) the first again has equal counts. To count the second, remove 1. Choose any subset of the other middle values to the left of the adjacent pair, with sizes \(L,R\) to its left and right. Their orders are forced as before. In a \(123\)-avoider there are \(R+1\) slots for 1 after the 2, plus the slot immediately before \(n\) only when \(R=0\). No earlier slot is legal, because 1, a subsequent left entry and \(n\) would form 123. In a \(321\)-avoider there are \(L+1\) slots before \(n\) and none after 2. Thus summing over subsets gives one more occurrence for \(123\); reverse-complement gives the same difference for \((n-1,1)\). The total occurrences differ by 2, hence the distributions differ. Finally at \(r=2\) the remaining \(132\) tie is settled at \(n=5\): the \((t,t^2)\) coefficients for \(123,132,321\) are \((22,2),(22,1),(20,2)\), respectively, by direct enumeration.

## Replay

Run node verify-equivalences.js. The finite check distinguishes all thirteen classes for cutoffs 2 through 6, checks the sharpness witness, and verifies the derivative difference in the two singleton cases. The counting argument above supplies the all-cutoff result. This comparison does not address other pattern sets or the log-concavity conjecture.
