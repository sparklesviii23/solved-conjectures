# Chin, Question 5.1 - Coupling a lower-tail random graph between two Erdős–Rényi graphs

Fix a graph $H$. Write $N_H(G)$ for the number of copies of $H$ as a subgraph of $G$. Set

$$
m_2(H)=\max_{F\subseteq H,\ e(F)\ge2}\frac{e(F)-1}{v(F)-2}.
$$

Take a fixed $\eta$ with $\eta_H<\eta<1$ in the replica symmetric range specified by the source. Let $p\gg n^{-1/m_2(H)}$ and put $q=\eta^{1/e(H)}p$. Give $G_{\mathrm L}$ the law of $G(n,p)$ conditioned on

$$
N_H(G(n,p))\le\eta\,\mathbb E N_H(G(n,p)).
$$

For every fixed $\varepsilon>0$ with valid edge probabilities, is there a coupling in which

$$
G(n,(1-\varepsilon)q)\subseteq G_{\mathrm L}\subseteq G(n,(1+\varepsilon)q)
$$

holds with probability tending to one?

The inclusion is on the common vertex set. No independence between the three graphs is required.

## Source

Byron Chin, [Finding thresholds and structure in discrete random models](https://dspace.mit.edu/server/api/core/bitstreams/7d81108c-f89c-43b3-a8f7-075f0b6ea89e/content), PhD thesis, Massachusetts Institute of Technology, 2026. See Section 5.1.1, pp. 106–107, and Question 5.1, p. 107. Definitions 5.1–5.3 on pp. 109–110 specify the graph counts and conditioning event.
