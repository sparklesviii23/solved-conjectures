# The role of the number of policy changes

Junyan Liu, Haipeng Luo, Zihan Zhang and Lillian J. Ratliff, [Online Learning for Uninformed Markov Games: Empirical Nash-Value Regret and Non-Stationarity Adaptation](https://proceedings.mlr.press/v336/liu26b.html), Section 5, second question, and Section 4.

For an opponent policy sequence $\nu^1,\ldots,\nu^K$, put

$$L=1+\sum_{j=1}^{K-1}\mathbf 1\{\nu^{j+1}\ne\nu^j\}.$$

Can a single learner improve the high-probability bound $\widetilde O(\sqrt{LK})$ for empirical Nash-value regret when $L$ is unknown, while retaining the worst-case guarantee $\widetilde O(K^{2/3})$? What is the optimal joint dependence on $K$ and $L$?

The benchmark is defined by the empirical Bellman recursion in Section 2 of the source. It uses all opponent mixtures observed in the sequence at each state, including those specified for states that were never reached.

Catalog reference V0882.
