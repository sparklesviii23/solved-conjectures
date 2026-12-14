# Proof for Problem 4.3 in two pattern classes

Let \(F_r(x,t)=\sum_{n\ge0}x^n\sum_{\pi}t^{\#\{i:\pi_i-\pi_{i+1}>r\}}\), where the inner sum is over permutations of length \(n\) that avoid the specified pair, and the empty permutation contributes 1. This convention agrees with [the source](https://arxiv.org/html/2408.15111v2#S4.SS1). The block descriptions are also used in Sections 3.3 and 3.4 of that paper for big descents.

## The class avoiding 123 and 132

At each position, the next entry must be one of the largest two unused values. Otherwise two larger values occur later, making either 123 or 132. Conversely, if this rule holds at every position, no such pattern occurs. Break the list of choices immediately after every selection of the largest unused value. Each block takes the top interval of remaining values, uses all but its maximum in descending order, and ends with its maximum. The block sizes are an arbitrary composition of \(n\).

The only drops inside a block have size 1. Between adjacent blocks of lengths \(a,b\), the drop is \(a+\mathbf1_{b>1}\): from the maximum \(m\) of the first block, the next entry is \(m-a\) for a singleton and \(m-a-1\) otherwise. This gives a coefficient formula for all \(r\ge1\): sum \(t^{\#\{i:a_i+\mathbf1_{a_{i+1}>1}>r\}}\) over compositions \((a_i)\) of \(n\).

For \(r\ge2\), split the series as \(F=1+S+L\), where \(S,L\) count compositions starting with a singleton or a longer block, respectively. Put \(u=t-1\), \(V=x^2/(1-x)\), and \(H=x^{r+1}/(1-x)\). A leading singleton does not create an \(r\)-descent. A leading longer block gives the baseline \(VF\), with an extra \(uH\) times each nonempty suffix and an additional \(ux^r\) times each suffix beginning with a longer block. Thus \(S=xF\) and \(L=VF+uH(F-1)+ux^r L\). Eliminating \(S,L\) gives
\[
F_r(x,t)=\frac{1-x-(t-1)x^r}
{1-2x-(t-1)x^r(1-x+x^2)}.
\]
At \(r=1\) the composition rule above applies without modification. The standard big-descent rational function is already given in the source.

## The class avoiding 132 and 213

Split at the descents into maximal increasing runs. If there is a first descent with top entry \(m\), no entry after that descent can exceed \(m\), since that entry and the two entries of the descent would form 213. No earlier entry in the first run can be smaller than a later entry outside the run, since that earlier entry, \(m\), and the later entry would form 132. Thus the first increasing run contains exactly the top interval of values. Repeat on the suffix. Conversely, increasing blocks on descending value intervals give an avoider: a triple inside a block is increasing; a triple across blocks cannot have the first value smaller than the last, as required by either forbidden pattern. Hence the block sizes again give all compositions of \(n\).

A boundary between lengths \(a,b\) drops by \(a+b-1\), from the top of the first interval to the bottom of the next. Therefore the weight is \(t^{\#\{i:a_i+a_{i+1}\ge r+2\}}\). To get a finite matrix for every \(r\ge1\), cap each size at \(r+1\), since a size at least \(r+1\) gives a drop greater than \(r\) at either boundary. Let \(w_i=x^i\) for \(1\le i\le r\), and \(w_{r+1}=x^{r+1}/(1-x)\). Let \(w\) be the row vector with these entries, and set
\[
M_{ij}=w_j t^{\mathbf1_{i+j\ge r+2}}.
\]
A nonempty composition with \(k\) blocks contributes to \(wM^{k-1}\mathbf1\); the initial weight supplies the first block and each transition supplies one block and its new boundary. Every entry of \(M\) has zero constant term in \(x\), so summing the formal geometric series gives \(F_r=1+w(I-M)^{-1}\mathbf1\).

## Example

At \(n=4\), \(r=2\), the first class has one qualifying drop exactly for the compositions \((3,1)\) and \((2,2)\). The second has one exactly for \((1,3),(2,2),(3,1)\). This yields \(6+2t\) and \(5+3t\).
