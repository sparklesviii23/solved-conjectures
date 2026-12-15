# The threshold bias of the a-Budget Hamilton Game

Sebastian Lüderssen, Fabien Nießen and Silas Rathke ask for the threshold for Hamilton cycles in [Maker Breaker Games on a Budget](https://arxiv.org/abs/2609.38138v1), Definition 5.2 and Problem 5.4, pages 18–19. The problem index is V4330.

In each round on the complete graph $K_n$, Maker first takes one free edge. Breaker can then take an integer $b$ of free edges with $0\le b\le q+B$. The nonnegative integer $q$ is the bias. The balance $B$ starts at zero.

- If $b\le q$, add $a(q-b)$ to the balance.
- If $b>q$, subtract $b-q$ from the balance.

Maker wins by taking all the edges of a Hamilton cycle. Breaker wins by taking at least one edge of every Hamilton cycle.

For every $0\le a\le 1$, determine the least bias $q_H(n,a)$ for which Breaker has a winning strategy.
