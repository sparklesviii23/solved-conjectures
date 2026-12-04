# Earlier marker construction

This is an independent lower-bound construction for \(k\ge2\) and \(n\ge10k+30\). The matching upper bound is Theorem 5 of [Bonato et al.](https://arxiv.org/html/2505.10727#S2), followed by monotonicity in \(k\).

In round 1 show \(k\) distinct singletons; translate by the selected source. The chosen vertex becomes empty, and each other round-1 vertex becomes a pair containing a fixed coordinate \(x\). In round 2 show \(k\) fresh pairs containing \(x\); all are unburned. Let \(D\) be the \(2k-1\) distinct second coordinates that occur in the two menus, and reserve another coordinate \(y\notin D\cup\{x\}\).

Put \(A=\lfloor3n/10\rfloor\) and \(B=\lfloor6n/10\rfloor\). For each \(3\le i\le n-4\), make \(k\) distinct weight-\(i\) offers as follows. Within each band assign one private coordinate \(p_i\) per round.
- **Early, \(3\le i\le A\):** include \(x,p_i\), omit \(y,D\) and all other early markers, and vary \(i-2\) fillers.
- **Middle, \(A<i\le B\):** include \(y,p_i\), omit \(x\) and all other middle markers, and vary \(i-2\) fillers.
- **Late, \(B<i\le n-4\):** take complements of sets containing \(x,y,p_i\) and \(n-i-3\) fillers, omitting all other late markers in the complement.

The respective filler pool sizes are \(n-(2k-1)-2-(A-2)\), \(n-2-(B-A)\), and \(B+2\). The bound on \(n\) ensures each pool has at least \(k\) coordinates, and each requested filler size is between 1 and the pool size minus 1. Thus the menu can have \(k\) choices, since \(\binom{F}{r}\ge F\) for \(1\le r<F\). Within each band, distinct private markers exclude containment even for late complements. From early to later bands use \(x\); from middle to late use \(y\). Any previously revealed pair also cannot be contained in a later offer, because early offers omit \(D\) and other offers omit \(x\).

All menus are fresh by weight or explicit construction. A source from round \(r\) has weight at most \(r\) through round \(n-4\). A source with weight below \(r\) cannot reach weight \(i>r\) by round \(i\); if the weight is exactly \(r\), reaching weight \(i\) requires containment, already excluded. The first source, of weight zero, cannot reach any later menu in time. Thus the offers through round \(n-4\) are legal.

In round \(n-3\) reveal \(k\) previously unrevealed vertices of weight \(n-2\), which are still unburned by the weight bound on older sources. In round \(n-2\), only these new offers could have burned any weight-\((n-1)\) vertices; counting even all \(k\) offers as sources, at most \(2k\) such vertices would burn (each was missing two coordinates). Since \(n\ge3k\), show \(k\) of the remaining fresh weight-\((n-1)\) vertices. One source leaves at least one vertex unburned. The game therefore lasts at least \(n-1\) rounds. □
