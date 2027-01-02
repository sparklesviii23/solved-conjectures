# Integer prices and Pareto protection for EFX

This sufficient condition applies to any number of agents and types, under strictly positive additive valuations. Each agent's values may be scaled by an arbitrary positive factor. In the chosen scaling set $p_g=\lceil\max_i v_i(g)\rceil$ for every item. Prices are positive integers. Write $p(X)$ for the sum of prices in a bundle.

**Lemma.** Suppose bundles $X_i$ form a complete allocation and an integer $K$ satisfies
$$K\le p(X_i)\le K+1,\qquad v_i(X_i)>p(X_i)-1.$$
Suppose moreover that anyone with $p(X_i)=K$ and $v_i(X_i)<K$ values every one-item remainder of every price-$K+1$ bundle at most $v_i(X_i)$. Then a complete EFX and Pareto optimal allocation exists if the latter comparison remains true under all weak Pareto improvements. In particular no extra comparison is needed if every low-price holder attains $K$, if all bundles cost $K$, or if all goods cost at least two.

Indeed any weak improvement must preserve every price total, as $p(Y_i)\ge v_i(Y_i)\ge v_i(X_i)>p(X_i)-1$ and the totals are integers with fixed sum. Pick a welfare maximizer among weak improvements. Every deletion from a low-price bundle leaves observer value at most $K-1$. Every deletion from a high-price bundle leaves at most $K$. Own utility exceeds $K-1$ and is at least $K$ except in the stated exceptional case, where the additional hypothesis handles it. If all prices are at least two, the bound $K-1$ applies to every deletion.

**Application with arbitrarily many exceptional goods.** Normalize a common type to value one and call its $m$ copies coins. For each of the $s$ other items $g$, set $t_g=\lfloor\max_i v_i(g)\rfloor$. Assume each maximum is nonintegral. Write
$$K=\lfloor(m+\sum_g t_g)/n\rfloor,\qquad r=m+\sum_g t_g-nK.$$
Suppose $s\le n-r$, all $t_g\le K$, and there exists a matching assigning each exceptional good to a distinct agent valuing it strictly above $t_g$. Then EFX and Pareto optimality coexist.

Give each matched agent their item and $K-t_g$ coins. Among the remaining agents give $r$ agents $K+1$ coins each and all others $K$. Exactly $m$ coins are used. The matched agents have price $K+1$ and value strictly above $K$. Everyone else attains their price. The lemma applies directly. There are finitely many weak improvements, so the proof is constructive by enumeration.

In particular if every exceptional item is worth strictly less than a coin to everyone, the condition reduces to $s+(m\bmod n)\le n$. Two arbitrary exceptional types with that many copies can therefore be handled even when agents disagree about their relative ranking.
