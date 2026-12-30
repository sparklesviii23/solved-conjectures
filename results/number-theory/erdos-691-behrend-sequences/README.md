# 463 · Erdős Problem #691 - A quotient series for Behrend sequences

**Status: Proved**

A set of positive integers is a Behrend sequence if its multiples have natural density one. The [written proof](PROOF.md) gives a necessary and sufficient series test.

For the $j$th generator $a_j$, divide each earlier $a_i$ by $\gcd(a_i,a_j)$. Use the resulting quotients and the original generators in two harmonic sums. Both sums can stop at $\lceil\sqrt j\rceil$. The proof compares each term of the series with the fraction of previously uncovered integers that $a_j$ covers.

Every fixed positive power of $j$ works as a cutoff after rounding up. A counterexample gives the exact limit of this reduction for nondecreasing cutoffs. The test still requires an infinite series.

See the [problem statement and scope](problem.md). The proof is written only. It has not been independently reviewed or formalized.
