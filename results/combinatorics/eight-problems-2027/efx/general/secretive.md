# Why a fixed partition cannot always serve a last chooser

**Proposition.** For every $n\ge3$, there are $n-1$ positive additive agents on at most four types of goods such that no partition into $n$ bundles lets **every** possible single bundle be reserved while assigning all remaining bundles acceptably to the agents. This obstructs one possible strengthening of questions 4 and 8. It leaves ordinary EFX open.

Take stocks $(1,n-3,2,5)$ for types $A,B,C,D$. Use one agent each with rows
$$
(10,1,1,4),\qquad (1,1,9,2)
$$
and $n-3$ agents with row $(1,9,1,1)$. A slot is acceptable if its value covers the largest value left by any one-item deletion in any slot. An individual must have at least two acceptable slots and a group of $k$ identical agents must have at least $k+1$, since one of these slots can be reserved.

Whenever present, each $B$ has to be a singleton. Otherwise deleting a companion from its slot leaves value at least nine to the last group. All eight other goods together have value eight, so that group would accept at most $n-3$ slots. This leaves exactly three slots for $A,C,D$. Both individual agents reject all the $B$ singletons. The first has six goods worth more than one, and the second has seven, among just three slots. Thus in each case a deletion can leave more than one.

Fix $A$ in the first of the three slots and distribute the two copies of $C$ and five of $D$ arbitrarily. The resulting 126 labeled choices give the following frequencies by number of acceptable slots for each individual agent.
$$
\begin{array}{c|rrr}
 &1&2&3\\\hline
1&76&22&4\\
2&22&0&0\\
3&2&0&0
\end{array}
$$
In detail, for $c_1+c_2+c_3=2$, $d_1+d_2+d_3=5$, put $a=(1,0,0)$. For each of the two rows $(x,y,z)$ restricted to $A,C,D$, compute $t_j=x a_j+y c_j+z d_j$. Count the $j$ with $t_j\ge\max_k(t_k-m_k)$, where $m_k$ is the least value of an item present there, zero for an empty slot. The script secretive.py performs these sums. In all choices one of the two agents has only one acceptable slot. This contradiction proves the proposition.

For contrast, if the final agent has the first row, ordinary EFX works with $A$ and $3D$ for the two copies of that row, $2C+2D$ for the second row, and all $B$ as singletons for the group. For the first row the largest deletion value is nine, for the second it is twenty, and for the group it is three. Each assigned bundle covers these values.
