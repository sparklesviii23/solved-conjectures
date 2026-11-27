# Arbitrarily many disjoint balanced quartet replacements

**Theorem.** Let \(T\) contain \(r\ge1\) disjoint pendant rooted quartets, each made of two cherries joined at its attachment root. Obtain \(U\) by changing the pairing of the four tips inside each of these \(r\) quartets, leaving the attachment points and the rest of the tree fixed. For every positive \(k\) and \(n\ge 3k+3\), \(T\) is strictly better than \(U\) on \(A_k(T)\). The placements of the quartets and the topology of the remaining tree are arbitrary.

For any given binary character on the four tips, the Fitch root set is unchanged by re-pairing. Four equal tips force their shared state. With three tips of one state the root set is also that singleton. With two tips of each state, the root set is ambiguous. In the two-against-two case, a pairing joining equal states in both cherries scores one. Either other pairing scores two. Accordingly there are two local orientations that gain one change when replacing the reference pairing, and two that lose one. Their reference scores are one and two, respectively. All other assignments contribute zero to the margin. The two nonzero cases have an ambiguous root in both trees.

Since every quartet retains its root set for every assignment, any number of these replacements changes the full score by the sum of their local changes. For each block term one can sum over the original reference tree with that quartet removed. Its remaining rooted part has \(m=n-4\) leaves. In the assignments with nonzero quartet contribution, the connecting edge costs zero because the quartet root is ambiguous. Write \(H_m(x)\) for the binary parsimony histogram of the remaining rooted part. Then exactly
\[
\sum_k \Delta_k(T,U)x^k = 2r\,x(1-x)H_{n-4}(x).
\]
The histogram is topology independent and equals \(2S_m(x)+2xS_{m-1}(x)\), with
\[
[x^j] S_m(x) = 2^j\binom{m-j-1}{j}.
\]
For \(j\ge1\) and \(m\ge3j+2\), the ratio of this coefficient to the preceding one is
\[
\frac{2(m-2j)(m-2j+1)}{j(m-j)}>1.
\]
Indeed if \(b=m-2j\ge j+2\), the denominator \(j(b+j)\) is at most \(2b^2\), whereas the numerator \(2b(b+1)\) is larger. The same bound applies to the shifted term \(xS_{m-1}\) with index \(j-1\) when \(j\ge2\). The cases with index zero use the positive constant coefficient and the convention that negative-index coefficients vanish. Thus \([x^{k-1}]H_{n-4}(x)>[x^{k-2}]H_{n-4}(x)\) whenever \(n\ge3k+3\), which proves the claim.

This exact formula allows any number of independently re-paired pendant quartets. It also supplies an independent check of the limit \(15/32\) for the repeated quartet example in [Spine_Asymptotic.md](Spine_Asymptotic.md).
