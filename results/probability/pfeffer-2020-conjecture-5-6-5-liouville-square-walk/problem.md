# Pfeffer, Conjecture 5.6.5 - Simple random walk on the dyadic square graph of a whole-plane Gaussian free field

Fix $0<Q<2$. Normalize a whole-plane Gaussian free field $h$ by $h_1(0)=0$, where $h_r(z)$ is the circle average at radius $r$ around $z$. For a closed dyadic square $S$ of side length $l$ and center $v_S$, set

$$
M_h(S)=e^{h_{l/2}(v_S)} l^Q .
$$

Retain $S$ if $M_h(S)\le 1$ and every strict dyadic ancestor has value greater than one. Join two retained squares by an edge if their boundaries share a line segment of positive length. A corner alone does not count.

Is simple random walk on this graph almost surely transient for every fixed $0<Q<2$? The simple walk is understood to choose a neighbor uniformly at each step.

## Source

Joshua William Pfeffer, [Frontiers of Liouville Quantum Gravity](https://dspace.mit.edu/server/api/core/bitstreams/3616d613-b621-4195-81af-120786d5927c/content), MIT doctoral thesis, 2020. See Conjecture 5.6.5 on page 194 and equations (5.1.1) and (5.1.2) on pages 143–144. Chapter 5 is joint work with Ewain Gwynne, Nina Holden and Guillaume Remy. The matter central charge is $25-6Q^2$.
