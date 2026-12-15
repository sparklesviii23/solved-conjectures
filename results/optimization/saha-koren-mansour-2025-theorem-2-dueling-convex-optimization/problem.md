# Output selection in dueling convex optimization

Aadirupa Saha, Tomer Koren and Yishay Mansour, [Dueling Convex Optimization with General Preferences](https://proceedings.mlr.press/v267/saha25a.html), Assumption 1, Theorem 2, the output-selection discussion and Section 5.

A comparison of $x$ and $y$ gives a random sign of mean $\rho(f(x)-f(y))$. The transfer $\rho$ is unknown. It is differentiable and nondecreasing. It satisfies $\rho(0)=0$ and $\rho'(z)\ge cp|z|^{p-1}$ for $|z|<r$. The objective is convex, Lipschitz and smooth on a bounded convex set.

How many comparisons are necessary and sufficient to return one point with excess objective value at most $\varepsilon$ and probability of success at least $1-\delta$? Theorem 2 gives an order $\varepsilon^{-4p}$ bound for visiting a good point without strong convexity. The output must specify a point.
