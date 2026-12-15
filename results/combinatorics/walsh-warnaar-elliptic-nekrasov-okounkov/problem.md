# Walsh and Warnaar, Conjecture 8.2

In a partition $\lambda$, let $a(s)$ count boxes to the right of $s$ and let $\ell(s)$ count boxes below it. Set $h(s)=1+a(s)+\ell(s)$. Delete rim hooks of length $r$ until none remain to get the $r$-core. Put

$$
\theta(z;p)=(1-z)\prod_{i\ge 1}(1-p^i z)(1-p^i/z).
$$

For each integer $r\ge 1$ and each $r$-core $\omega$, define

$$
F_{r,\omega}=\sum_{\mathrm{core}_r(\lambda)=\omega}T^{(|\lambda|-|\omega|)/r}
\prod_{\substack{s\in\lambda\\ r\mid h(s)}}
\frac{\theta(u q^{a(s)+1}t^{\ell(s)};p)\theta(u^{-1}q^{a(s)}t^{\ell(s)+1};p)}
{\theta(q^{a(s)+1}t^{\ell(s)};p)\theta(q^{a(s)}t^{\ell(s)+1};p)}.
$$

Is $F_{r,\omega}$ independent of $\omega$ in $\mathbb Q(u,q,t)[[T,p]]$?

Adam Walsh and S. Ole Warnaar state the conjecture in [Modular Nekrasov–Okounkov formulas](https://www.mat.univie.ac.at/~slc/wpapers/s81walshwar.pdf), Conjecture 8.2. Seamus Albion Ferlinc and Joshua Jeishing Wen give the formulation in [Ext operators for wreath Macdonald polynomials](https://arxiv.org/abs/2508.10772v1), Section 4.4.3, equation (4.10). The proof uses $x=q^{-1}$ and $y=t$.
