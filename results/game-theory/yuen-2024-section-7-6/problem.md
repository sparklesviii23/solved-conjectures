# Yuen, Section 7.6 - Approximate envy-freeness in graphical cake cutting

Sheung Man Yuen, [Fair Division of Resources: From Indivisible Goods to Cakes](https://shermanyuen.github.io/phd-thesis.pdf), National University of Singapore, 2024, Section 7.6, page 122.
See also Definition 2.6, Section 7.2 and Lemma 7.2.1.

## Question

A finite connected graph is a divisible cake.
Each edge is an interval.
Each agent $i$ has a nonnegative additive nonatomic valuation $u_i$ with $u_i(G)=1$.
Valuations can differ between agents.

An allocation covers the graph.
Each share is a connected finite union of closed edge intervals.
Two shares can meet at finitely many points.

Is there a finite universal $\alpha$ such that every such instance has an allocation $(A_1,\ldots,A_n)$ with

$$
u_i(A_i)\ge u_i(A_j)/\alpha
$$

for every pair of agents $i,j$?
