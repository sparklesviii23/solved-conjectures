# Identifying a resetting diffusion from its exit law
A proof note for physics question #6.

**Theorem.** Let a Brownian diffusion with generator (D d^2/dx^2+\mu d/dx) start at a **known** point (x\in(0,L)) of a known absorbing interval. At the unobserved times of an independent Poisson process with rate (r>0), it restarts at one unknown fixed (y\in(0,L)). The exact joint law of the exit time and the labeled absorbing endpoint uniquely determines (D>0,\mu\in\mathbb R,r>0,y), including (y=x). One experiment suffices. This is exact identifiability, not a noise or sample-complexity theorem.

For endpoint (b\in\{0,L\}) write (d_b(z)=|z-b|), (\tau_b=1) for (b=L) and (-1) otherwise, and (J_b(z;s)) for the no-reset exit-time Laplace transform including the indicator that exit is at (b). Solving (DJ''+\mu J'=sJ) with (J_b(b)=1) and zero at the other endpoint gives
$$
J_b(z;s)=\exp(\tau_b\mu d_b(z)/(2D))
\frac{\sinh(k(s)(L-d_b(z)))}{\sinh(k(s)L)},
\qquad k(s)=\sqrt{s/D+\mu^2/(4D^2)}.
$$
With (A(z)=1-J_0(z;s+r)-J_L(z;s+r)) and (q=r/(s+r)), first-reset renewal gives
$$
F_b(s)=J_b(x;s+r)+q A(x)\frac{J_b(y;s+r)}{1-q A(y)}.
$$
Indeed the Laplace transform of the survival function before the first reset is (A(z)/(s+r)), and the same equation for a process started at (y) sums all subsequent renewals. Every contribution is nonnegative for positive real (s).

For any fixed interior (z), as (s\to\infty), let (a_z=d_b(z)/\sqrt D), (C_z=\exp(\tau_b\mu d_b(z)/(2D))), and (B_z=d_b(z)(r+\mu^2/(4D))/(2\sqrt D)) (all depend on the endpoint). Then
$$
J_b(z;s+r)=C_z e^{-a_z\sqrt{s}}(1-B_z/\sqrt{s}+O(s^{-1})).
$$
This follows by expanding (k(s+r)) and noting that the hyperbolic sine ratio divided by (e^{-k(s+r)d_b(z)}) differs from one by an exponentially small amount. Also (q A(x)/(1-q A(y))=r/s+O(s^{-2})), since both no-reset exit transforms are exponentially small.

**Recovery.** From (F_b) measure (a_b=-\lim_{s\to\infty}\log F_b(s)/\sqrt s). It equals (\min(d_b(x),d_b(y))/\sqrt D). Define (C_b=\lim e^{a_b\sqrt s}F_b(s)). The endpoint is direct-start dominated exactly when (C_b>0), equivalently (d_b(x)\le d_b(y)); equality belongs here because the reset contribution is smaller by (1/s). Otherwise (C_b=0) and (s e^{a_b\sqrt{s}}F_b(s)\to rC_y>0). At least one endpoint is direct-start dominated since (d_0(z)+d_L(z)=L). Choose one, then set
$$
D=(d_b(x)/a_b)^2,\qquad
\mu=2D\log C_b/(\tau_b d_b(x)).
$$
At that same endpoint the reset term is (O(s^{-1})) relative to the leading direct term, so
$$
B=\lim\sqrt{s}\big(1-e^{a_b\sqrt{s}}F_b(s)/C_b\big)=B_x,
\qquad
r=2\sqrt D B/d_b(x)-\mu^2/(4D).
$$
If both endpoints are direct-start dominated, (y=x). Otherwise the other endpoint determines (d_b(y)=a_b\sqrt D) and hence (y). The labels exclude a reflection ambiguity. At (r=0) the location (y) is unidentifiable; this explains the strict rate assumption.

The data here are ideal transforms at arbitrarily large (s), where they can be exponentially small. The proof does not imply stable recovery from finitely many trajectories or noisy data. Related work on resetting and inverse first passage: [Evans, Majumdar and Schehr](https://arxiv.org/abs/1910.07993) and [Abundo](https://arxiv.org/abs/2410.16889). The note makes no priority claim.
