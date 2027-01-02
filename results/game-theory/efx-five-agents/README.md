# EFX allocations for five agents

[Paper](paper.pdf) · [LaTeX source](paper.tex) · [Run the checks](verify.sh) · [Verification record](verification.txt)

## Problem

For five agents with nonnegative additive valuations, does every finite collection of indivisible goods admit a complete EFX allocation? Goods may be distinct and each agent can have a different ranking. EFX requires $v_i(X_i)\ge v_i(X_j\setminus\{g\})$ for every observer $i$, recipient $j$ and good $g\in X_j$, including goods worth zero to the observer.

## Results and scope

**The unrestricted five-agent question remains open here.** The following results give existence under partial ranking information and for several classes with unbounded numbers of goods.

* With four agents' valuations known, a partition of up to [seven goods](reserve-boundary.md) can leave any bundle for the fifth agent. Given also the fifth agent's ordering of individual goods, one can partition up to [eight goods](ordinal-boundary.md) before seeing that agent's other preferences. At most one comparison then determines the assignment. Both bounds are sharp for these information requirements. [Two possible valuations](two-choices.md) show why the second guarantee can fail at nine goods.
* The [ranking constructions](ordering.md) and [public ranking proof](ordinal-boundary.md) extend the partition guarantees through arbitrarily many ordered blocks of one or two lower goods. The same methods give EFX when the agents split into groups with opposite rankings.
* Starting from an EFX allocation, [insertion](tail.md) and [pair insertion](pair-extension.md) permit a different exceptional agent at successive steps. With unanimous comparisons between blocks, each block can contain up to three goods in arbitrary internal order. [Upper assignments](activation.md) handle up to five upper goods above a repeated lower good and one more lower good.
* Further cases use [picking orders](picking.md), [private pools](groups.md) and [nested groups](hierarchy.md). For fixed types and valuations, [abundant goods](abundant.md) and [zero values](threshold.md) give EFX and fractional Pareto optimality once all stocks are sufficiently large.
* For at most ten goods of **at most four types**, the [exhaustive Hall test](cones.md) covers all nonnegative real valuations.

The [reservation example](secretive.md) and the [two-dissenter obstruction](two-dissent.md) concern extra requirements on the partition or on preserving previous utilities. Neither gives a counterexample to ordinary EFX.

## Reproduction

Use Bash, Python 3 with its standard library, GCC with C++20 support and `diff`. Leave assertions enabled. From this directory run either command.

~~~sh
./verify.sh
./verify.sh --full
~~~

Both modes check the small reservation examples, the public ranking and assignment constructions, and the two-profile obstruction. The default runs one Hall calculation. Full mode reruns the exhaustive four-type computation and compares the output with [five.log](five.log). See the [coverage proof](cones.md) for the real-valued domains. The construction tests illustrate specific proof steps and the exhaustive calculation has the stated type and stock limits.

## Background

The four-agent theorem motivates the five-agent question. See [EFX Allocations Exist for Four Agents with Additive Goods](https://arxiv.org/abs/2612.45371v1). The arguments here await independent review. There is no Lean formalization.
