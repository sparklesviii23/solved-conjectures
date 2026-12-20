# Erdős Problem #332 · Bounded gaps between recurring differences

For a set $A$ of positive integers, let $D(A)$ consist of those differences $a-b$ with $a,b\in A$ that have infinitely many representations. Which conditions on $A$ suffice for $D(A)$ to have bounded gaps?

The statement uses signed differences. For infinite $A$, this convention gives a symmetric set containing zero. Bounded gaps on the positive half-line and bounded gaps on the whole line are then equivalent.

The question is recorded in Erdős and Graham, *Old and New Problems and Results in Combinatorial Number Theory* (1980), p. 50. See [Thomas Bloom's catalogue, Problem #332](https://www.erdosproblems.com/332) and [Erdős Ledger](https://erdosledger.com/).

## Scope

Positive upper density is a classical sufficient condition. Positive upper Banach density also suffices by a translate argument. The [written proof](PROOF.md) gives a separate condition on finite patterns in the differences of tails. The condition can hold at zero upper Banach density.

Yi Yu's [two-progression result](https://zenodo.org/records/24720989) concerns pairs of arithmetic progressions with a common start. It gives a sharp radius under its hypotheses. The test here uses symmetric convex sets of integer points in any fixed dimension. Symmetry is part of the hypothesis, and the radius estimate allows a constant depending on the dimension. Stefan Creadore's [translated-tail criterion](https://zenodo.org/records/25262788) uses disjointness of shifted tails.

Problem #332 asks for sufficient conditions. The theorem characterizes a stronger conclusion when the offset is zero. It also gives an equivalent test for bounded gaps when finitely many offsets are allowed. It makes no claim that every set of recurring differences with bounded gaps contains a Bohr neighborhood.
