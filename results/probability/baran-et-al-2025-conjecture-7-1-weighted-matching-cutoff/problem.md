# Baran, Hermon, Šarković and Sousi, Conjecture 7.1 - Entropy and cutoff for a weighted random matching

Let $G_n$ be connected finite graphs with a common degree bound. Their orders $N_n$ are even and tend to infinity. Add a uniform perfect matching. Give each new edge weight $\varepsilon_n\in(0,1)$ and each original edge weight one. Keep parallel edges.

The discrete-time walk chooses an incident edge in proportion to its weight. Let $t_n(\delta)$ be the total variation mixing time at error $\delta$, with the maximum taken over starts on the realized graph. Let $h_n(x)$ be the entropy of the position just after the first matching step from $x$, for a fixed matching. Let $h_n$ be its average over vertices.

Assume $h_n(x)\asymp h_n$ uniformly in $n,x$ and $h_n=o(\log N_n)$. Does the walk have cutoff with high probability, with

$$
t_n(\delta)\asymp\frac{\log N_n}{\varepsilon_n h_n},
\qquad \frac{t_n(\delta)}{t_n(1-\delta)}\longrightarrow1
$$

in the sense of an order bound with high probability and a ratio limit in probability for every fixed $0<\delta<1/2$?

## Related questions

Open Problem 7.2 asks if the hypothesis can be replaced by $\max_x h_n(x)=o(\log N_n)$. Conjecture 7.3 concerns the sufficient condition $\varepsilon_n\log N_n\to\infty$.

## Source

Zsuzsanna Baran, Jonathan Hermon, Anđela Šarković and Perla Sousi, [Phase transition for random walks on graphs with added weighted random matching](https://doi.org/10.1007/s00440-024-01342-9), Probability Theory and Related Fields. See Definition 1.1 and Section 7.1 of the [accepted manuscript](https://api.repository.cam.ac.uk/server/api/core/bitstreams/4dbc3d29-8b82-4a35-8230-ad57a301f866/content).
