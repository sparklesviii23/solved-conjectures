# 219 · Ben-Eliezer et al., Section 5 - Critical checking probability for the simple cumulative knowledge process

**Status: Proved**

For each check depth $k\ge5$, the critical value has the exact limit formula

$$
p_0(k)=\lim_{n\to\infty} r_{k,n},\qquad F_{k,n}(r_{k,n})=1,\quad 0<r_{k,n}<1,\quad n\ge3.
$$

The polynomial $F_{k,n}$ is a finite sum over increasing trees with marked births. The [proof](paper.pdf) gives its integer coefficients up to a common denominator. Each root gives a lower bound. Taking the largest root through size $n$ gives increasing lower bounds with the same limit. The formula gives no rate of convergence.

Survival has positive probability exactly for $p<p_0(k)$. At equality the process dies out almost surely. For every $k\ge5$,

$$
0.39<p_0(k)\le 0.5.
$$

For $k=5$ the lower bound improves to $0.391$. These decimals are strict lower bounds. The limit formula specifies the critical value.

- [Question, definitions and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Polynomial calculation](verify.py) and [exact output](verification.txt)

Run `sh verify.sh` here. The calculation uses size 13 for the numerical lower bounds. A second enumeration checks small sizes.
