# Manthey and van Rhijn, Section 5 - Improving paths for scalar k-means

Let $X$ be a set of $n$ distinct points on the real line. Split it into $k$ nonempty clusters. The cost is

$$
\Phi=\sum_C\sum_{x\in C}(x-\operatorname{mean}(C))^2.
$$

A move transfers one point between clusters. Both clusters must stay nonempty. The cost must decrease strictly after the means are recomputed. A local optimum admits no such transfer.

Does every initial clustering have a path to a local optimum with a number of moves bounded by a polynomial in $n$ and $k$?

## Source

Bodo Manthey and Jesse van Rhijn, [Worst-Case and Smoothed Analysis of the Hartigan–Wong Method for k-Means Clustering](https://doi.org/10.4230/LIPIcs.STACS.2024.52). STACS 2024, LIPIcs 289, 52:1–52:16. See Section 5, page 52:14, under “Worst-case construction.” The question has no separate number.

## Scope of the result

The proof bounds one choice of improving path. It gives a bound in terms of four-point spans, an expected bound under Gaussian perturbations and a bound for separated hierarchies. The worst-case question for unrestricted input remains open.
