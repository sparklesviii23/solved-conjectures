# An explicit alternating-site construction with arbitrary positive head widths

All claims are sufficient constructions, not a proof of the full conjecture. They do not assume an asymptotic tree theorem or a table of small trees. The companion script checks examples; the proofs are below.

## 1. Notation and result

Use a spine
\[
 X_1,Z_1,X_2,Z_2,\ldots,Z_{k-1},X_k\qquad(k\ge3).
\]
Each site may independently carry a list of true heads, each with a positive number of child leaves, and further direct leaves. At \(X_i\) denote the numbers of heads and directs by \(d_i,x_i\), respectively, and put \(T=\) total number of children of all X-heads. At \(Z_j\) write \(g_j,z_j\) for the numbers of heads and directs, \(C_j\) for the total number of their head-children, and \(G=\sum g_j\). Put
\[
 B=k-1+\sum_i(d_i+x_i)+\sum_j C_j.
\]

**Theorem A.** Suppose either \(T=0\), or at least one Z-head has exactly one child. If
\[
                       z_j\ge (B-1)(3T+G)\qquad(1\le j<k)
\]
the lobster has an \(\alpha\)-labeling. The exact and typically much smaller local budgets in §4 suffice instead. In particular, extra direct leaves are allowed independently without a parity condition. The lower bound concerns the Z sites only: no positive lower bound on any X count occurs.

**Theorem B.** If \(k\ge4\), replace the condition on a one-child head by the arithmetic condition in §5, with the corresponding direct-leaf budgets. This includes the case where the common gcd of the internal junction spacings there is 1, regardless of any child widths.

**Theorem C.** For exactly one true head of positive width \(a_i\) at each \(X_i\), no direct leaves at X sites and no true heads at Z sites, the much smaller local condition
\[
       z_{i-2}+z_{i+1}\ \ge\ \lfloor a_i/2\rfloor\qquad(2\le i<k)
\]
suffices, with absent \(z\)'s zero. In particular, an individual direct leaf between successive X sites suffices for \(k\ge4\) and interior widths at most 3; the two end widths are unrestricted. See §6 for a sharper form.

## 2. Rank layout and independently reversible gaps

Let A and B be the color classes containing X and Z, using their sizes also as names. Give each color its own ranks starting at zero. If the edge sums of ranks are precisely \(0,\ldots,A+B-2\), use the A ranks themselves as labels, and \(A+B-1-r\) for B rank \(r\). This proves the asserted \(\alpha\)-labeling.

Order the B vertices from left to right:
* at \(X_i\), list the \(d_i+x_i\) true heads and direct leaves in any order;
* at \(Z_j\), reserve a block of \(1+C_j\) ranks for \(Z_j\) and its head-children.

Write the Z block as \([D_j,D_j+C_j]\). Choose an orientation independently for each such block. Sign \(\epsilon_j=+1\) puts \(Z_j\) at \(R_j=D_j\); sign \(-1\) puts it at \(R_j=D_j+C_j\). Its other ranks have the form \(R_j+\epsilon_j u,\ 1\le u\le C_j\). Distribute these offsets among its heads in their prescribed numbers. The A ranks put the X sites in their spine order, with gaps for the other A vertices. A gap must contain its own Z-heads, but may contain child leaves of X-heads anywhere, and direct leaves of any Z site.

Here is the local check. Suppose \(X_j,X_{j+1}\) have ranks \(p,q=p+1+r\). All the edges assigned to this gap, **including both** incident spine edges of \(Z_j\), should use exactly
\[
                  [p+D_j,\;q+D_j+C_j].
\]
These intervals fit in order: the intervening B ranks, if any, belong to the neighboring X site and their sums with this X rank fill exactly the intervening scores. The same statement holds at the two ends. In the positive orientation give the gap positions A offsets \(s=0,\ldots,r-1\) from \(p+1\), with the right X at \(r\). Subtract \(p+1+D_j\) from scores. The left spine edge gives \(-1\). Each of the \(r+1\) remaining A slots, including the right X, contributes its own index \(s\) if attached to \(Z_j\). A Z-head in slot \(s\) additionally gives the scores \(s+u\) for its assigned children. A foreign leaf with parent rank \(P\) instead gives the score \(s+a\), where \(a=\epsilon_j(P-R_j)\). Thus the target besides \(-1\) is exactly \(0,\ldots,r+C_j\). In the negative orientation read the slots from \(q-1\) backwards and subtract each score from \(q-1+D_j+C_j\). This gives the very same rule, and the terminal X at \(r\) is now the left X. This proves independent reversibility, not a global symmetry assumption.

Any further \(Z_j\)-directs can be prefixed to this local list. They contribute initial identity slots and translate every existing position and target by their number. Thus unused direct leaves never require pair or congruence conditions.

## 3. Ordinary transport of Z-head children

Select another junction \(\ell_j\ne j\) and orient \(j\) towards it. All signs are fixed first; then
\[
        b=b_j=\epsilon_j(R_{\ell_j}-R_j)>C_j
\]
since B blocks are disjoint and ordered. A direct leaf of \(Z_{\ell_j}\) placed here produces the move \(s\mapsto s+b\). All the other ordinary slots will be local direct leaves except for true Z-heads. When \(g=g_j=0\) and no other work is assigned here take \(r=0\).

For \(g>0\) put \(r=g b\). Label the heads in any order by \(t=1,\ldots,g\), putting head \(t\) at \(s_t=r-tb\). For each offset \(u\) assigned to that head, the extra score \(s_t+u\) now occupies that target. Put \(t\) donor leaves at the positions
\[
                  s_t+u,\ s_t+u+b,\ldots,r+u-b .
\]
Their scores transport the occupied target to \(r+u\). Positions used for different \(u\)'s are disjoint modulo \(b\); the heads and the terminal X are in a different residue, since \(0<u<b\). Every intervening slot is a local direct leaf. The asserted score set follows. If \(c_t\) is the width of head \(t\), the donor demand is \(V_j=\sum t c_t\); the native demand is \(U_j=r-g-V_j\).

## 4. A flexible transport path for all X-head children

Assign every X-head child individually to any junction having a one-child Z-head. Theorem A allows the same junction for all. If no child is assigned to a particular junction, §3 suffices there. Otherwise put the chosen one-child Z-head at position zero and give its child offset \(1\), producing extra score \(1\). Other heads receive offsets \(2,\ldots,C_j\). With \(g=g_j\), start a moving vacancy at \(v=1\): the score \(v\) is already supplied and the slot \(v\) still unused. Process the X children assigned here, in any order. For parent B rank \(P\), let \(a=\epsilon_j(P-R_j)\ne0\). In the instructions below an arrow from a slot means the indicated foreign leaf is put there. A step of size \(b\) called for as a donor is an \(\ell_j\)-direct.
* If \(a>0\), take \(v\to v+a\) with the requested child and advance the vacancy to \(v+a\).
* If \(a=-d<0\) with \(b\nmid d\), let \(h=\lceil d/b\rceil\). Follow \(h\) donor steps of size \(b\), the one requested step \(-d\), then \(h\) more donor steps. The new vacancy is \(v+2hb-d\). The two runs are in different residues modulo \(b\), all slots used are \(\ge v\), and the new endpoint is strictly above every used slot.
* If \(a=-hb\) for \(h\ge1\), take \(h+1\) donor steps from \(v\), ending at \(v+(h+1)b\). Simultaneously use the disjoint cycle starting at \(v+1\), with \(h\) donor steps and the requested step \(-hb\) back to \(v+1\). This is below the new endpoint and disjoint since \(b>C_j\ge1\).

In each case fill all skipped positions in the half-open interval from old to new vacancy by native direct leaves. The only additional outstanding score is at the new endpoint. The length advance is at most \(|a|+2b\le3(B-1)\).

At the end put \(r=v+gb-1\). Use \(g\) further donor steps on the moving path from \(v\) to \(r+1\). Put the other \(g-1\) heads at \(r-tb\) for \(1\le t<g\), with the transport chains of §3. Their smallest possible position is \(v+b-1>v\). The heads, first child's path, and other chains use distinct residues \(r,r+1,r+2,\ldots,r+C_j\) modulo \(b\). The slot \(r\) remains the terminal X. This proves the local score condition.

Let \(T_j\) be the number of assigned X children. The exact donor demand \(V_j\) is the number of donor steps in the three cases above, plus \(g+\sum_{t<g}t c_t\) for the finish; the native demand is \(U_j=r-g-T_j-V_j\). The disjointness proof guarantees it is nonnegative. **For all gaps together, only**
\[
                      z_i\ge U_i+\sum_{j:\ell_j=i} V_j
\]
**is needed.** The sum of all these right sides is at most \(\sum r_j\le(B-1)(G+3T)\), proving the uniform version. The construction is particularly local when several one-child pivots are available.

## 5. Arithmetic alternative for unrestricted widths

Choose all orientations positive except the last one negative (so every gap has a donor directed towards an existing junction, for instance its nearest one in that direction). More generally any choices satisfying §3 work. Select an internal index \(1<j<k-1\). Let \(P\) run over all B ranks of X-heads, repeated according to their numbers of children, and write
\[
  S=\sum_P\epsilon_j(P-R_j),\qquad
  d=\gcd_{\ell\ne j}|R_\ell-R_j|.
\]
The hypothesis of Theorem B is \(d\mid S\) for some such layout. Because the signed offsets \(\epsilon_j(R_\ell-R_j)\) include both signs, nonnegative integers \(m_\ell\) exist with
\[
                  S+\sum_{\ell\ne j}m_\ell\epsilon_j(R_\ell-R_j)=0.
\]
Indeed start with a signed Bézout expression and add a nonnegative zero combination involving any negative-coefficient term and a term of opposite offset until all coefficients are nonnegative.

The following elementary observation supplies an explicit finite padding bound. A zero-sum list of nonzero integer steps of absolute value at most \(L\) can be the displacement list of a permutation of a consecutive interval after adjoining at most \((L-1)L(L+1)/2\) zero steps. While \(+a\) occurs at least \(b\) times and \(-b\) at least \(a\) times, remove \(b\) copies \(+a\) and \(a\) copies \(-b\); these realize cyclic translation by \(a\) on \(a+b\) cells. In the remainder one sign has every multiplicity below \(L\), or one more removal would be possible. Thus the common total absolute weight of either sign is at most \((L-1)L(L+1)/2\). Decompose the remainder into inclusion-minimal nonempty zero-sum lists. In any order their partial sums before the successive steps are distinct, since a repetition would give a proper zero-sum sublist. They form a cycle, and their span is at most that list's positive weight. Translate the minimum to zero, fill unused cells in the span with fixed points, and concatenate. This proves the bound.

Use this permutation before the ordinary §3 list at \(j\). Its nonzero terms are exactly the prescribed X-child leaves and the \(m_\ell\) extra donors; its zero steps use native \(Z_j\)-directs. All remaining gap slots and targets translate together. It suffices to add to the ordinary §3 budgets \(m_\ell\) at every \(\ell\ne j\) and \((L-1)L(L+1)/2\) at \(j\) using \(L=B-1\), or the actual maximum displacement if smaller. This proves Theorem B. The same argument works with independent zero-sum lists in multiple gaps.

## 6. Sharper packets for exactly one X head and no Z heads

In Theorem C the B ranks are \(2i-2\) for the head at \(X_i\) and \(2j-1\) for \(Z_j\). All the intervals of §2 have \(C_j=0\). One may also insert any remaining children of the first and last X heads before \(X_1\) and after \(X_k\): the parent ranks are 0 and \(B-1\), so these fill precisely the corresponding initial and final score intervals.

Choose nonnegative integers \(t_1,\ldots,t_{k-1}\) with \(t_1\le a_1,\ t_{k-1}\le a_k\) and
\[
               b_i=(a_i-t_{i-1}-t_i)/2
\]
a nonnegative integer for each interior \(i\). It is enough that \(b_i\le z_{i-2}+z_{i+1}\). For the stated simpler bound take \(t_1=0\) and \(t_i=(a_i-t_{i-1})\bmod2\) successively. All \(a_i\ge1\) ensure validity. In gap \(j\) use \(t_j\) transpositions, each consuming one child from each adjacent head (displacements \(+1,-1\) in slot order).

Split the remaining \(b_i\) pairs of children of head \(i\) between \(Z_{i-2}\) and \(Z_{i+1}\) within their individual capacities. These splits can be made independently: the only two users of \(Z_j\) are heads \(j-1,j+2\), and they can share a single direct leaf of \(Z_j\). For the common part, take one pair from each and one such direct leaf in gap \(j\), with shifts \(+3,+3,0,-3,-3\), realized by the transpositions \((0\ 3),(1\ 4)\). For the unmatched pairs at \(i\), one direct from \(Z_{i+1}\) gives \(+2,-1,-1\) in gap \(i\); one direct from \(Z_{i-2}\) gives \(+1,+1,-2\) in gap \(i-1\). These are rotations on three cells. Thus the usage of a direct donor is the maximum, not the sum, of its two assigned counts. All these packets concatenate in their gaps and leftover directs give identity slots. This proves Theorem C.

## 7. Deterministic stress replay

Use the companion `bermond_full_04_apron.py` with Python 3, asserts enabled. It reconstructs all actual vertices and edges independently from the final two rank lists and checks the full label set and all differences. The three counters are profiles, edges, and used-or-leftover Z-directs (A/B) or shared donors (C). A test profile in B with no solution to the requested arithmetic congruence is skipped; no claim is made for a skipped profile. The observed output was:

```
A 3000 8994194 8556309
B 2857 5977987 5514110
C 3000 481431 16465
```

These finite examples are not used to infer the theorem.
