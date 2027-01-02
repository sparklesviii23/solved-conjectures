# EFX and Pareto optimality on finite ranges of three-type inventories

The checks cover complete allocations of indivisible goods. Goods of one type have the same value to each particular agent. Different agents can assign different values. Every valuation entry is strictly positive.

| Agents | Types at most | Total goods at most | Assumptions and conclusion | Supply vectors checked | Leaf regions |
|---|---|---|---|---:|---:|
| 3 | 3 | 11 | Strictly positive additive, EFX and Pareto optimal | 41 | 3,159,567 |
| 4 | 3 | 9 | Strictly positive additive, EFX and Pareto optimal | 22 | 1,468,239 |

Both bounds cover every inventory with at most three copies of each type. The computation covers arbitrary positive real valuations in these ranges.

## Reproduction

Run in this directory using GCC and Python 3, with assertions enabled. Logs report the number of recursion nodes and successful leaves. The unit of coverage is a product of valuation cones up to permutations of agents. Timings on stderr are incidental. Allow several minutes for full replay.

~~~sh
g++ -std=c++20 -O3 -march=native cones.cpp -o /tmp/cones
python3 batch.py 3 1 11 /tmp/cones > /tmp/three.log
python3 batch.py 4 1 9 /tmp/cones > /tmp/four.log
diff three.log /tmp/three.log
diff four.log /tmp/four.log
python3 control.py
~~~

For one case, use e.g. `/tmp/cones 3 1 2 2 2`. The inputs are number of agents, Pareto flag and supply counts. The shared implementation needs `hall.inc` at compile time. The separate control enumerates all $4^8$ allocations in [Mahabadi, Ramakrishnan and Tarnawski, Theorem 1](https://arxiv.org/abs/2610.29201). It finds 168 EFX allocations with 73 utility profiles. Each of the 24 maximal EFX profiles admits a Pareto improvement. This independently reproduces that obstruction with eight types.

## Coverage proof

When there are at most as many goods as agents, maximize welfare among injective assignments to distinct agents. EFX is immediate. Under strict positivity every Pareto improvement must preserve nonempty bundles at each current recipient, so would be another injection with larger welfare. Otherwise there are enough items to split identical types into labeled subtypes to reach the listed number, if necessary. Sorting stocks loses nothing by type symmetry.

A valuation row is a point in the nonnegative orthant of dimension $t$. The recursive calls maintain finitely generated cones. The domain of a cone is its relative interior, starting with the strictly positive orthant. Testing a linear form $v\cdot d$ on the rays gives its sign. If no ray is negative and some ray is positive, it is strictly positive on the relative interior. If both signs occur, split along its zero hyperplane. We take both open sides and also the relative interior of the section, including all relevant ties. For a contiguous group of identical cones, enumerate the numbers of agents in each child, since their labels can be permuted. Every possible profile is covered.

Here is why Cell::child obtains all rays. Keep old rays on the appropriate side, including those on the cut. For each crossing pair $x,y$ with $a=d\cdot x>0>b=d\cdot y$, use $ay-bx$ and remove the common integral factor. Only crossings on two-dimensional faces are needed. Indeed an extreme ray newly formed by the cut lies in the relative interior of a face whose dimension drops by one under intersection with the hyperplane. That face must have dimension two, and its two extreme rays share at least $t-2$ independent active normals, counting equalities. These are among the recorded constraints. In the dimensions used, at most two normals are required. No added primitive normal is parallel to an earlier one since it takes both signs. The initial normals are also pairwise nonparallel. Extra rays would still lie in the cone. The origin is implicit. The sum of generating rays lies in the relative interior.

The arithmetic uses signed 64-bit integers. For the reported runs all constraint entries are bounded by 11, and primitive extreme ray entries by $3!\,11^3$ from minors. The ray test keeps only two-face crossings, so this bound continues to apply. Even counting all $23^4$ possible normals, a normalized section of dimension at most three has at most $2(23^4+4)$ vertices by Euler's formula or the lower-dimensional bounds. Dot products, sums of rays and the two products forming a new ray fit the stated type.

## Certifying both requirements

Bundles are indexed in mixed radix, with digit bounds given by supplies. Each next choice is a nonempty subbundle of the remaining goods. For a candidate $X$, every EFX difference $v_i(X_i-X_j+e_k)$ for $k$ present in $X_j$ must be nonnegative throughout the cone. By positivity, when goods outnumber agents an EFX allocation cannot have an empty bundle. The search can order bundles of agents with identical domains when looking for a single robust solution.

To rule out domination, enumerate **all** reallocations $Y$ with nonempty bundles, without the ordering restriction. For each row test $v_i(Y_i-X_i)$. A potential improvement needs a nonnegative possibility in every row and a strictly positive possibility in some row. A mixed sign allows both possibilities, and agents choose their valuations independently. If no such reallocation exists then $X$ is Pareto optimal everywhere in the product. Partial reallocations cannot improve more than some completion.

If one allocation cannot yet be certified, try the interior representatives, choose a mixed EFX comparison or a mixed comparison from a potential dominator and split. Each cut resolves a comparison on all descendants, and only finitely many comparisons exist. A failed representative would stop the batch with a nonzero exit code. The success logs record full traversals.

## A sufficient supply of a lowest-valued type

Suppose all values are strictly positive. There are $m$ copies of type $A$, which every agent weakly ranks last. Normalize each row to give $A$ value one. Give every other item to any highest normalized bidder. Write $b_i$ for the resulting own values and $L=\max_i b_i$. If
$$m\ge\sum_i\max(0,\lceil L-1-b_i\rceil),$$
complete EFX and Pareto optimality coexist, with any numbers of agents and types.

Give each agent the indicated number of copies first. Every own value now lies in $[L-1,L]$. Assign the rest one at a time to an agent with smallest current value, preserving a spread of at most one. Every observer values every bundle at most as much as its holder does, by the bidder rule. Removal of any item reduces that valuation by at least one, proving EFX. The allocation maximizes total normalized welfare, proving Pareto optimality. This sufficient condition does not hold for arbitrary stocks.

## Larger profiles

The optional randomized profile driver in frontier.cpp supplements the all-real checks. Run the program without arguments for one explicit instance, giving the agent count, three supplies and three integer values per agent on stdin. The output shows each EFX allocation with either an improvement or an OK marker. With arguments `8843 100000 n` the program draws 100,000 profiles with replacement for a fixed number $n$ of agents and stops at the first one without an EFX and Pareto witness. Profiles share supplies within batches of 100 trials, and value draws include ties and near-ties. Runs for $n=3,4,5$ each found witnesses throughout. These are samples only and need not be distinct.

The Pareto check only tries inclusion-minimal bundles reaching the old utility for each recipient except the last. This is exhaustive because surplus items can be moved to the last agent, who strictly benefits if anything moves. The EFX pruning uses the necessary bound $n u_i\ge v_i(\text{all goods})-(n-1)\max_g v_i(g)$ obtained by summing comparisons.
