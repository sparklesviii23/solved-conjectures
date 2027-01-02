# EFX and Pareto optimality for three types of goods

[Paper](paper.pdf) · [LaTeX source](paper.tex) · [Run the checks](verify.sh) · [Verification record](verification.txt)

## Problem

For any number $n$ of agents and any stocks of three types of indivisible goods, does some complete allocation satisfy both EFX and Pareto optimality? Values are strictly positive, real and additive. Each agent assigns the same value to every copy of a type.

An allocation $X$ is EFX if $v_i(X_i)\ge v_i(X_j\setminus\{g\})$ for every observer $i$, recipient $j$ and good $g\in X_j$. It is Pareto optimal if no redistribution of the indivisible goods weakly improves every agent's utility and strictly improves at least one.

## Results and scope

**The unrestricted question remains open here.** The following proofs give guarantees for arbitrary populations, finite ranges and fixed valuation matrices.

* At most $n+3$ goods suffice for a positive answer. The [first two extra goods](two-extra.md) allow any number of types. The [third extra good](three-extra.md) uses three types and an exhaustive computation on five residual goods. The [favorite-type argument](contested.md) covers additional inventories.
* The [valuation-cone proof](cones.md) handles every positive real valuation with three agents and up to eleven goods or four agents and up to nine goods.
* The [two-exception proof](two-exceptions.md) establishes existence for every inventory $(m,1,1)$. The [singleton tests](singleton.md) and [price bounds](band.md) give further cases with one singleton.
* For each fixed valuation matrix, [two sufficiently large stocks](two-growing.md) suffice regardless of the third. The proof uses [abundant goods](abundant.md) and the [effective threshold](threshold.md). A [finite decision procedure](decision.md) characterizes the possible failing inventories as a finite set and finitely many arithmetic rays. The description is computable for real algebraic valuations. Its bounds depend on the input matrix.
* Other sufficient conditions use [private types](private.md), [common scores](scores.md), [integer prices](loads.md), [a small pool](small-pool.md) or [personalized bivalued preferences](tickets.md). The last construction treats multiplicities encoded in binary and gives a separate sufficient condition for some three-valued rows.

[Duplicating all agents and goods](replication.md) can destroy the efficiency of every duplicated EFX allocation. The initial example itself admits EFX and Pareto optimality. This limits proofs that require efficiency to survive replication.

## Reproduction

Use Bash, Python 3 with its standard library, GCC with C++20 support and `diff`. Leave assertions enabled. From this directory run either command.

~~~sh
./verify.sh
./verify.sh --full
~~~

Both modes check the finite reduction in [five-residual.cpp](five-residual.cpp), run the construction tests, verify the replication example and sample larger profiles. The default runs two small cone calculations. Full mode instead replays the exhaustions and compares the output with [three.log](three.log) and [four.log](four.log). The [coverage proof](cones.md) explains why the subdivisions include valuation ties. The randomized samples and implementation tests are separate from the exhaustive proofs.

## Background

Section 13.2 asks whether efficiency can accompany EFX for three types. See [EFX Allocations Exist for Three Types of Goods](https://arxiv.org/abs/2612.43424v1). The arguments here await independent review. There is no Lean formalization.
