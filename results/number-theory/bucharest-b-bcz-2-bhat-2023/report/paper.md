# Exact preperiods and periods of finite helicoids

**Pomirleanu Vlad-Andrei**

Bucharest report 413 · 25 December 2026 · Proposed proof

**Abstract.** Repeated differences in a finite row eventually settle into a cycle. The construction doubles a cycle as many times as desired and allows any prescribed delay before repetition begins. Together with the restriction on periods, this gives exactly the powers of two as possible cycle lengths.

## Question and argument

For [Bhat, Cobeli and Zaharescu, Problem 1](https://arxiv.org/abs/2309.03922), with finite rows of nonnegative integers, the possible pairs are exactly
\[
           (P,C)\quad\text{with}\quad P\ge0,\qquad C=2^h,\quad h\ge0.
\]
In particular the request for *every* positive integer \(C\) has a negative answer. The new part here is a repeatable doubling construction with no upper bound on \(h\).

## The two maps

Write \(U\) for the left edge of the successive absolute differences, beginning with the first entry of the input row. A helicoid step is \(T=U^6\). The ordered layer includes its initial row, so equality of layers is equivalent to equality of those rows. Initial segments evolve autonomously. If a prefix has length \(m\), let \(w_0,\ldots,w_{m-1}\) be the last entries of its successive difference rows, including the initial and the one-element rows. Appending \(z\) to the prefix appends to its image the result of the \(m\) folds
\[
                         z\longmapsto |w_i-z|
\]
in order. This follows by performing the differences on the enlarged row.

Integer orbits are eventually periodic since the maximum never increases. Around a period of a prefix the return on the next entry is nonexpanding. On a cycle it preserves all distances, by iterating the inequalities around the cycle. An isometry of a finite subset of the line fixes or exchanges its endpoints and hence has order at most two. The period of \(U\) therefore stays the same or doubles at each extension, beginning at one. Passing to \(T\) divides a nontrivial \(U\)-period by two.

The argument works temporarily over the nonnegative rationals. A finite construction can be scaled to integers by homogeneity.

## A controllable part of the difference array

Any positive word \(W=(W_0,\ldots,W_{n-1})\) can be used as the right edge of a prefix of length \(n\) that returns after two applications of \(U\). Fill its triangular array by addition from that edge. In coordinates \(d_{t,j}\) for difference order \(t\) and column \(j\), set \(d_{t,n-1-t}=W_t\) and \(d_{t,j}=d_{t+1,j}+d_{t,j+1}\) elsewhere. All these differences have the required sign. Transposing the triangle exchanges the input and the left edge, and reverses the word \(W\). Thus along successive applications, the prefix drives the tail alternately by \(W\) and its reverse.

For a tail of \(k\) entries, the first \(n\) difference steps update all tail entries simultaneously. With the direction's current driving value in position zero, the update in position \(j\) is the absolute difference of positions \(j-1,j\). The remaining tail output is obtained by applying \(U\) to the \(k\) entries after those \(n\) steps. In particular for an extra entry there are also \(k\) final folds after the first \(n\) steps, determined by the preceding tail.

Suppose the full row has even exact period \(L\) under \(U\). Call its \(L\) successive applications passes, indexed by \(r\). In a forward pass let \(p_j^r(t)\) denote tail entry \(j\) after \(t\) of the first \(n\) updates. In a reverse pass define it after \(n-t+j-1\) updates. Use \(p_0^r(t)=W_t\) in both directions. These shifted indices align the two triangles. The argument uses only common interior indices. A regular interval is an integer interval of these indices on which all the entries are positive and, for every edge \(t,t+1\), every pass and \(1\le j\le k\),
\[
                 p_{j-1}^r(t)=p_j^r(t)+p_j^r(t+1).                 \tag{1}
\]
In the forward direction the updated entry is the one at \(t+1\). In reverse it is the one at \(t\).

The argument maintains the extra condition that \(p_1^r(t)\ne p_1^s(t)\) on this interval whenever \(r,s\) have opposite directions. Arbitrarily long intervals are available for \(k=1,L=2\). Choose \(W=(1,6,\ldots,6,1)\) with an odd number of sixes, and first tail entry \(x=2\). The tail calculation is
\(x\mapsto x-1\mapsto 7-x\mapsto6-x\), interchanging 2 and 4. At aligned times immediately after the first 1 in the forward pass and immediately before the final 1 in the reverse pass the values are 1 and 3. Across the sixes both alternate with their complements to 6. This gives (1) and the extra condition, trimming either end as needed.

## Programming a new entry

Fix \(k,L\) and a desired length \(D\) to retain. The argument shows that a sufficiently long regular interval enables an extension with period \(2L\) and a regular interval of length at least \(D\). The prefix may change, but the original \(k\) tail entries at all pass boundaries are preserved.

Write \(E b(t)=b(t+1)\). For any array \(b\) supported well inside the regular interval, replace
\[
        W\ \text{by}\ W+(1+E)^{k+1}b,\qquad
        p_j^r\ \text{by}\ p_j^r+(1+E)^{k+1-j}b.                   \tag{2}
\]
Take padding of at least \(k+3\) at either end. Formula (1) is preserved. Whenever all changed entries remain positive this is a genuine orbit, since the updates on the interval still use the same signs, and outside it all the boundary values are unchanged. The new prefix is filled by addition as before. In particular the \(k\)th driving entry for a new coordinate changes by \(b(t)+b(t+1)\). The differences between the old passes at every aligned cell remain unchanged.

Choose an interior edge interval \(P\le t<Q\) of odd length, as long as needed, with the sum
\[
                \sum_r\sum_{t=P}^{Q-1}(-1)^{t-P}p_k^r(t)>0.      \tag{3}
\]
Two adjacent choices of the same odd length have sums adding to the sum of their two positive outer entries over all passes. At least one choice works.

First take \(b(t)=H\) on the vertices \(P<t<Q\), zero elsewhere. For the new coordinate write its value at a vertex as \(b(t)+u(t)\). On entering this block, at every updated *interior* vertex, use the signed rule \(u_{\rm new}=p_k^r(t)-u_{\rm old}\), where \(t\) labels the corresponding edge in either direction and the driver denotes its value before (2). On exiting the block use \(u_{\rm new}=|p_k^r(t)-u_{\rm old}|\). Everywhere else use ordinary folds, including the final \(k\) folds of each pass. This defines a continuous 1-Lipschitz return map \(F\) of the half-line independent of \(H\), piecewise affine with slopes \(\pm1\).

For sufficiently large input each whole block subtracts the alternating sum in (3) for that pass. Indeed the signed composition over an odd number of edges is that sum minus the input, with an absolute value at the exit. Reversing the odd list preserves the alternating sum. All other folds subtract their nonnegative parameters for large input. Thus \(F(x)<x\) eventually. Since \(F(0)\ge0\), its fixed set is a nonempty compact interval \([a,b_*]\), possibly a point. It is an interval by nonexpansion. The endpoints are rational. Taking \(H\) sufficiently large makes the entire calculation valid with strictly positive regular interior vertices on a neighborhood of this interval in the half-line, since only finitely many signed paths on a compact set occur. In particular the signed rule really is the indicated branch of the absolute difference.

If the fixed point is unique, there is no zero on its cyclic trajectory. In fact at a zero one may start the cyclic composition at that vertex. It maps 0 to 0, is nonnegative, and has affine slope \(+1\) immediately on the right, so it fixes a small interval. Transporting that interval back to the original starting position preserves distances by the return identity, a contradiction. This argument uses the actual folds with \(H\) fixed, which agree locally with the calculation above. Consequently at a unique fixed point the return is locally a reflection, as local slope \(+1\) would give more fixed points. Two nearby rational points equidistant from it give period \(2L\). The whole regular interior remains available.

## Turning an identity interval into a reflection

Suppose \(a<b_*\). At every step the map from the starting parameter \(x\in[a,b_*]\) to the current value is an isometry, since the full return is the identity. Each value is therefore affine with slope \(+1\) or \(-1\), with no zeros for interior \(x\). Write \(y^r(t;x)\) for these values inside the regular block, including \(H\). They satisfy (1) at depth \(k+1\) with the modified drivers. In particular the slopes with respect to \(x\) alternate along each pass.

Restrict to a long stretch of even \(t\)'s away from the boundary and away from a reserved subinterval of length \(D\). On these even indices write
\[
                         y^r(t;x)=c_r(t)+s_r x,\quad s_r=\pm1.
\]
For \(r\ne s\), the difference \(c_r(t)-c_s(t)\) on even indices is a **nonconstant** polynomial in \(t\) of degree at most \(k\). To see this, subtract (1) in the two passes, fixing \(x\) in the interval first. Applying \((1+E)^{k+1}\) to the difference of the two depth-\(k+1\) sequences gives zero because \(W\) is the same. Multiplying by \((-1)^t\) changes that equation into vanishing of the ordinary \((k+1)\)st difference, so the resulting sequence is polynomial on this finite interval. A constant polynomial would imply equality of the two \(p_k\)'s on the interior, then successively of all the preceding \(p_j\)'s. For opposite directions this contradicts the extra condition. For the same direction the entire tail states would coincide at some common time of the two passes, accounting for the shifts of at most \(k-1\) in the reverse indexing. The driving prefix is identical for equal directions, so the next pass boundaries would coincide. This contradicts exact period \(L\). The modification (2) preserved these distinctions.

It follows that there are as many consecutive even indices as desired on which the ordering of the \(c_r\)'s is strict and constant, and each pairwise difference is strictly monotone. One can cut at the roots of all the difference polynomials and their derivatives, at most \((2k-1)\binom L2\) real points, discarding possible equalities. This bound depends only on \(k,L\). Thus all the length requirements in this step can be fixed in advance.

For a chosen even vertex \(t\), decreasing \(b(t)\) by a positive amount subtracts that amount from the *signed* target \(y^r(t;x)\) simultaneously in all passes. If one pass is the unique minimum at a chosen parameter \(v\), one can lower its signed value to zero at \(v\), or at any sufficiently close parameter \(w\), leaving the other passes strictly positive for \(x\) near \(v\). Take only nonadjacent such vertices. The old \(p_k\)'s after this further change are positive, since on an affected edge they equal the sum of the two new signed targets at its ends, and the unchanged neighbor is strictly positive. Higher drivers up to \(W\) are positive by (1). A changed signed target at \(v\) may be slightly negative. Take the threshold shifts smaller than all the unchanged neighbor values and every nonselected positive margin. These checks at \(x=v\) suffice because the drivers are independent of \(x\).

Here is the exact effect in a coordinate transported along the original affine branches. At each position express the running value as its signed affine formula evaluated at a running parameter \(x\). At an unchanged nonzero cell the parameter stays the same. At a selected cell whose signed formula is \(x-w\), the absolute value replaces \(x\) by \(w+|x-w|\), a lower reflection. For formula \(w-x\) it replaces \(x\) by \(w-|x-w|\), an upper reflection. These descriptions also apply to any original zero at an endpoint of the identity interval, by extending the interior affine formulas. At the upper endpoint every such zero has slope \(-1\), and at the lower endpoint every such zero has slope \(+1\). There is at least one zero at either endpoint, or the identity would extend past it. At a zero starting value the final fold supplies the zero. Cyclically consecutive copies of the same reflection with unchanged intervening parameter have the effect of just one.

Choose three reflections. Among the even indices just selected, the least intercept in each nonempty slope class is attained by a fixed pass. If there are both classes, let
\[
                   h(t)=(\min_{s_r=-1}c_r(t)-\min_{s_r=1}c_r(t))/2.
\]
The lower-envelope pass has slope \(+1\) for \(x<h(t)\), slope \(-1\) for \(x>h(t)\). The thresholds are strictly monotone. For a single class give the threshold the constant value \(+\infty\) for slope \(+1\), or \(-\infty\) otherwise.

* If at least two thresholds exceed \(b_*\), use two lower reflections at those vertices near \(v=b_*\). All original endpoint reflections are upper ones and occur outside the block. The two lower reflections lie on the same pass, with no endpoint reflection between them. The upper reflections therefore act as one.
* If at least two are below \(a\), interchange upper and lower and use \(v=a\).
* Otherwise, with at least eight indices to start, at least three distinct thresholds lie in \((a,b_*)\). Choose \(v\) strictly between the smallest and the middle of those three. Use one upper and two lower reflections near \(v\), with no other zeros.

In the last case read the cyclic list beginning with the two successive lower reflections. In the first two cases use the same convention after negating the parameter if needed. Put the lower thresholds at \(v-\epsilon,v+\epsilon\) in that traversal order and the upper one at \(v\), for small rational \(\epsilon>0\). The parameter follows
\[
 v-2\epsilon\ \longmapsto\ v\ \longmapsto\ v+2\epsilon\
       \longmapsto\ v-2\epsilon .
\]
All three reflections are strict on this trajectory. Any repeated upper reflection is inactive after the first. All other cells have positive margins by finiteness. Thus near this point the cyclic return is a reflection, and a small nonzero rational perturbation yields a two-cycle. Cutting the trajectory at an ordinary pass boundary gives the claimed row. The cyclic description avoids any need to evaluate the physical folds at a negative starting entry if \(a=0\).

## Induction and preperiods

The new row has exact period \(2L\), since the preceding prefix with its \(k\) tail entries still has exact period \(L\) and the last entry has doubled on return. Indeed the tail values at pass boundaries did not change, and the driving prefix always has period dividing two, so no shorter even return can appear. An odd return could only have period one, excluded by the first tail alternating between 2 and 4. For the new regular interval take the reserved interior stretch, disjoint from all chosen vertices. Both rounds of the new entry there have positive regular signs, and the differences of opposite first-entry passes are unchanged. This completes the extension.

For any finite number of extensions, choose the required interval lengths backwards, starting with a positive final length, then take a sufficiently long initial string of sixes. The construction is finite and rational at each stage. Clearing denominators yields every \(U\)-period \(2,4,8,\ldots\), hence every desired \(T\)-period \(2^h\).

Finally start with a row on a \(T\)-cycle of length \(C>1\). Follow the prefix obtained by omitting the last coordinate backwards around its cycle, undoing each of the six \(U\) steps by reversing all last-coordinate folds with \(z\mapsto z+w_i\). Over \(C\) such backward steps the prefix is restored and the last coordinate increases by a positive amount. A prefix with all right-edge entries zero must itself vanish, working backwards from its right edge. A vanishing prefix would make the original row fixed. Thus the backward chain eventually exceeds the cycle maximum and is nonperiodic. Each further backward step from a nonperiodic point increases the preperiod by exactly one. From the first nonperiodic point on the chain this gives every positive preperiod as well as the original zero. For \(C=1\), the row \((1,6P+1)\) works directly.

## Evidence and checks

The earlier random search only certified a finite range and gave no induction. The proof above uses two features absent from that approach, the adjustable additive triangle and the ability to impose separated reflections. The exact-arithmetic check in [construct.py](construct.py) exercises these steps. It is a check on the construction, not an assumption in the proof. A useful independent test is to alter the initial regular word and compare all reconstructed rows with direct absolute differences.

Replay from this directory with

```sh
for w in 55 77 135
do
  python3 -B construct.py --width "$w" --steps 2
done
python3 -B construct.py
```

The first three trials exercise interior, upper-endpoint and lower-endpoint placement respectively. The final one gives six successive extensions. Each final period is checked by directly recomputing the full triangle up to and including its first return. See [check.log](check.log).

## Sources and evidence

[Original question](https://arxiv.org/abs/2309.03922) · [Problem statement](../problem.md) · [Earlier material](../paper.pdf)

[check.log](check.log) · [construct.py](construct.py)
