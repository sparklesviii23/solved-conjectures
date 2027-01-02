# EFX allocations for four types of goods

[Paper](paper.pdf) · [LaTeX source](paper.tex) · [Run the checks](verify.sh) · [Verification record](verification.txt)

## Problem

Can any number $n$ of agents divide every inventory of four types of indivisible goods completely and satisfy EFX? Valuations are nonnegative, real and additive. Each agent values all copies of a type equally. EFX requires
$$
v_i(X_i)\ge v_i(X_j\setminus\{g\})
$$
for every observer $i$, recipient $j$ and good $g\in X_j$, including goods worth zero to the observer.

## Results and scope

**The unrestricted four-type problem remains open here.** Several cases allow arbitrarily large inventories.

* If at least $n-1$ agents rank a common type weakly last, [insertion](tail.md) extends a three-type allocation to every supply of the fourth type. The proof also covers low blocks of up to three goods with arbitrary internal rankings. [Pair insertion](pair-extension.md) permits one unrestricted observer.
* Suppose every agent ranks both upper types weakly above both lower types. With exactly $n$ upper goods, [the price sweep](two-levels.md) permits arbitrary lower stocks and disagreement within both tiers. [Assignment changes](slot-sweep.md) give further tests for upper bundles. When a lower type is a singleton, [the assignment construction](activation.md) allows any total of at most $n$ upper goods.
* [Picking orders](picking.md), [private pools](groups.md) and [nested groups](hierarchy.md) give further sufficient conditions. In particular, split the four types into two pairs. Each agent may prefer either pair, ordering its two types freely, provided the agent ties both types of the other pair and values each weakly below either preferred type. Every stock vector then works.
* For fixed valuations, [abundant goods](abundant.md) and the [extension to zero values](threshold.md) give EFX and fractional Pareto optimality when all four stocks are sufficiently large. The required threshold depends on the valuations.
* For five agents and at most ten goods, the [exhaustive Hall test](cones.md) covers every nonnegative real valuation on at most four types.

The examples on [two dissenters](two-dissent.md) and [reserving any bundle](secretive.md) show limitations of utility-preserving insertion and advance commitment to a partition. They leave ordinary EFX existence open.

## Reproduction

Use Bash, Python 3 with its standard library, GCC with C++20 support and `diff`. Leave assertions enabled. From this directory run either command.

~~~sh
./verify.sh
./verify.sh --full
~~~

Both modes check the [assignment implementation](activation.py), [price exchanges](levels.py) and [reservation example](secretive.py). The default includes one Hall calculation. Full mode reruns the exhaustive subdivision on all 26 supply vectors and compares the output with [five.log](five.log). The [coverage argument](cones.md) explains the finite proof. The individual construction tests exercise only the specified steps of the general arguments.

## Background

Section 13.2 asks about extending the three-type theorem to four or more types. See [EFX Allocations Exist for Three Types of Goods](https://arxiv.org/abs/2612.43424v1). The arguments here await independent review. There is no Lean formalization.
