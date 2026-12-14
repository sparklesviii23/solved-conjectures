# A bare internal site removes the singleton-head condition

Read §1–§3 of 04_apron.md first; the present argument uses the same rank layout and independently reversible gaps. No table or probabilistic result is needed.

**Theorem.** In the notation there, let \(k\ge4\) and suppose at least one \(X_i\), \(1<i<k\), has nothing off the spine. All other sites may have arbitrary lists of positive head widths. If
\[
                         z_j\ge(B-1)(G+3T)\quad(1\le j<k)
\]
then the lobster is \(\alpha\)-labelable. In particular the width-one Z-head, and all divisibility conditions of 04_apron, are unnecessary. Only the actually used direct-leaf counts in the proof are required; all further direct leaves at Z are free.

Reverse the whole spine if necessary so the bare intermediate site is \(X_{j+1}\) with \(1\le j\le k-3\). Orient all Z blocks positively except the final one. Thus \(Z_{j+1}\) is a donor at positive offset
\[
                        b=R_{j+1}-R_j=C_j+1
\]
because no B ranks from \(X_{j+1}\) intervene. For every ordinary gap use any donor in its directed sense (for instance the immediate one) and §3. We describe where to send all X-head children.

## 1. At least one true head at the earlier junction

Suppose \(C_j>0\). Open the ordinary §3 construction at this gap, before its terminal X. Its \(t=g_j b\) slots have supplied exactly
\[
                       [0,t-1]\cup[t+1,t+b-1].
\]
Thus in a stretch of \(b\) pending targets exactly one is missing. We can advance \(t\) by a positive length \(L\), consuming that many A positions, so as to get the same condition at \(t+L\) and install any one X-head child. Its displacement is \(a=P-R_j\ne0\). Insertions below use only donor leaves of displacement \(b\), native leaves of displacement zero and the one child of displacement \(a\).

Subtract \(t\). If all \(L\) rows are donors, together with the pending \(1,\ldots,b-1\) their scores are \(1,\ldots,L+b-1\). It suffices to delete target \(L\) and supply 0 instead.

* If \(a=-d<0\), take \(L=d+b\). Replace the donor at row \(d\) by the child, so that the score \(L\) becomes 0.
* If \(a>0\), write \(a=h b-u\) with \(h=\lceil a/b\rceil\), \(0\le u<b\). Take \(L=h b+u\). For \(0<u<b\) put the child at row \(u\), and use native leaves at rows
\[
              0,b,\ldots,(h-1)b;\qquad
              u+b,u+2b,\ldots,u+(h-1)b .
\]
The first chain changes \(hb\) to 0. The second changes \(u+hb=L\) to \(u+b\), and the child replaces \(u+b\) by \(hb\). Empty chains have the stated net effect with identical endpoints.
* For \(u=0\) the same first chain changes \(L=hb\) to 0. Place the child at row 1 and native leaves at \(1+b,\ldots,1+(h-1)b\). The child changes \(1+b\) to \(1+hb\), exactly canceled by the second chain. The residue 1 is distinct from 0 since \(b\ge2\).

All unspecified rows are donors. The displayed row lists are disjoint and lie in \([0,L-1]\). Each step uses at most \(|a|+2b\le3(B-1)\) slots. When all children have been processed, the current \(t\) is the terminal X coordinate and contributes the single missing score \(t\). Native direct-leaf padding goes at the beginning of the gap, as in 04_apron §2.

## 2. No true head at the earlier junction

Here \(b=1\). Among \(j,j+1\), choose an internal index \(p\) with \(1<p<k-1\). At gap \(p\) the other of the pair has offset \(+1\) or \(-1\), and there is a further junction on the opposite side with offset of opposite sign and magnitude \(d>0\). Represent the two offsets temporarily as \(-1,+d\), negating all displacements if necessary; any permutation realizing negatives of the desired displacements is converted back by reversing both its rows and its images.

In this gap prefix the ordinary construction with independent permutation packets. Each packet installs one X-head child. For a child of converted displacement \(a>0\), use the rotation with displacements \(+a,(-1)^a\). For \(-a<0\), write \(r=d+1,\ h=\lceil a/r\rceil,\ s=hr-a\). Use \(L=2hr-a+1=hr+s+1\) rows with \(2h\) copies of \(+d\), the single child \(-a\), and all other displacements \(-1\). Here are explicit placements:
* If \(s<r-1\), put \(+d\) on rows \(ir,ir+s+1\), \(0\le i<h\), and the child at \(hr\).
* If \(s=r-1\), so \(a=(h-1)r+1\), put \(+d\) at \(ir\) for \(0\le i\le h\), and \(ir+1\) for \(0\le i<h-1\); put the child at \(a\).

To verify, add 1 to every image. A displacement \(-1\) now acts identically, and \(+d\) jumps by \(r\). In the first case the first progression takes 0 to \(hr\), the child sends \(hr\) to \(s+1\), and the second progression ends at \(hr+s+1=L\). In the second case the first progression alone takes 0 to \((h+1)r=L\), while the second progression with the child closes a separate cycle beginning at 1. Thus in either case the translated image set is \(1,\ldots,L\). Row disjointness follows from the displayed residues. A threefold \(B-1\) bound follows from \(L=a+2s+1\le a+2d+1\) and, here, \(d\le B-2\) because the two unit-spaced ranks and this donor are ordered with the center in between.

## 3. Budget and exact scope

Across all gaps the ordinary chains use \(g_i b_i\le g_i(B-1)\) slots each. All extra packets and single-hole steps use at most \(3(B-1)T\) slots in total. No direct leaf is used twice. Thus even the total number of used direct leaves does not exceed the individual bound in the theorem, proving sufficiency. Any surplus at each site supplies independent fixed points. This result does not require all junctions to have true heads, comparable numbers of direct leaves, or any bound on head widths. It is not a proof for sparse-direct profiles.

## 4. Stress replay

The companion `bermond_full_04_onehole.py` verifies both packet rules for 26,880 displacement/stride pairs each, then assembles actual α-labelings in both branches. It independently reconstructs the original tree and tests every edge difference. With assertions enabled the output here was:

```
[1750, 1750] [2122189, 2481479] 4603668
```

The test examples are not a claim of completeness by enumeration.
