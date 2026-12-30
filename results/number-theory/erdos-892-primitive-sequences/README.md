# 462 · Erdős Problem #892 - Primitive sequences with prescribed growth and density

**Status: Proved**

The [problem](problem.md) asks when a primitive sequence can stay below a constant multiple of a given sequence. It also asks when a primitive set can occupy a positive fraction of each interval $[1,2^{n_i}]$.

The [written proof](PROOF.md) gives two necessary and sufficient conditions.

- For the termwise bound, assign weights to the integers. Measure the fraction of weight on strict multiples of each integer. A uniform bound on the resulting sum permits selection of a primitive sequence.
- For the density bound, solve a finite linear program for each prefix of the cutoffs. The required set exists exactly when the optimum stays bounded away from zero. The proof also covers arbitrary increasing integer cutoffs starting at $2$.

Both criteria require a uniform bound over all prefixes. The separate gcd case was proved previously. This entry contains a written argument only. It has not been independently reviewed or formalized.
