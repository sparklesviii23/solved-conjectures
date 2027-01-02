# A lattice-point bound for early contacts in Erdős 261(ii)

Here a contact at step $H$ means $2r_{H-1}\in\{H,H+1,H+2\}$. This includes every possible finite end, split, or cofinite end. The contact steps of a fixed start depend only on the absolute path in [the contact formulas](contacts.md). All logarithms are in base two.

**Theorem.** Fix $0<\varepsilon<1$. Among the integers $H\in[N,2N]$, the number admitting a contact from *some* diagonal start $n=H-s\ge2$ with $1\le s\le(3-\varepsilon)\log N$ is
$$
 O_\varepsilon\big(N^{1-\varepsilon/6}(\log N)^{3/2}\big).
$$
The same estimate holds for the number of such pairs $(H,s)$. In particular, even when both the starting integer and the binary choices are allowed to vary, this is $o(N/\log N)$.

## 1. Encoding a contact

Let $r_n=n$ and $r_j=2r_{j-1}-j b_j$ with any $b_j\in\{0,1\}$. At a contact choose $b_H=1$, so $r_H\in\{0,1,2\}$. For a nonnegative integer $x=\sum_j e_j2^j$ with binary digits $e_j$, put $D(x)=\sum_j j e_j2^j$. Use the integers
$$
 B=\sum_{j=0}^{s-1}b_{H-j}2^j,\qquad q=2^s-B.
$$
Both $B$ and $q$ are odd. Unrolling gives $r_H=2^s(H-s)-HB+D(B)$. Since $B$ and $q-1$ are complementary $s$-bit words, $D(B)+D(q-1)=(s-2)2^s+2$, and $D(q-1)=D(q)$ by oddness. Thus
$$
 Hq=T+D(q)-c,\qquad T=2^{s+1},\quad c=2-r_H\in\{0,1,2\}. \tag{1}
$$
Fix $s$ and $c$. Write $Q=T/N$. Since $0\le D(q)\le s q$ and $T\ge4$, every solution has $Q/4\le q\le 2Q$ for large $N$. Also $Q\le2N^{2-\varepsilon}$. For $Q\le N^{1-\varepsilon/6}$ the theorem's bound per pair $(s,c)$ follows by counting $q$, since each determines $H$. Hence assume $Q>N^{1-\varepsilon/6}$.

## 2. Short arcs of hyperbolas

Choose a sufficiently small fixed constant $a>0$, and let $W$ be the largest power of two at most $a(Q^2/N)^{1/3}$. Thus $W\to\infty$ and $W=o(Q)$. Partition the possible $q$ into cells $[q_0,q_0+W)$ where $W\mid q_0$. There are $O(Q/W)$ cells. Because there is no carry,
$$
 D(q)=D(q_0)+D(q-q_0).
$$
In this cell all lattice points $(q,H)$ in (1) satisfy
$$
 |H-f(q)|\le E,\qquad f(x)=\frac{T+D(q_0)-c}{x},\qquad E=C W\log N/Q
$$
for a fixed large $C$. Here $E=o(1)$ uniformly, and on the whole cell $|f'|\asymp N/Q$, $f''\asymp N/Q^2$. The latter bounds follow from $x\asymp Q$ and $T+D(q_0)-c\asymp NQ$.

Subtracting the tangent line at $q_0$ from the vertical coordinate preserves areas. Hence any triangle of three such lattice points has area at most
$$
 C'\left(\frac{NW^3}{Q^2}+\frac{W^2\log N}{Q}\right)
 \le C'\left(a^3+a^2(Q/N^2)^{1/3}\log N\right)<\frac12
$$
for small enough $a$ and large $N$. A noncollinear lattice triangle has area at least $1/2$ by its integer determinant. Therefore all points of the cell lie on one line.

## 3. Counting distinct heights on a line

If a cell has at most two points or the line is horizontal, there are at most two distinct heights $H$. Otherwise take points at the least and greatest horizontal coordinates $x_1,x_3$. For any intermediate point at $x_2$, linear interpolation and the error bound imply that the chord of $f$ through $x_1,x_3$ exceeds $f(x_2)$ by at most $2E$. Since $f''\gg N/Q^2$, the same difference is at least a constant times $(N/Q^2)(x_2-x_1)(x_3-x_2)$. This follows by subtracting a quadratic of second derivative $\min f''$ and using convexity. Hence every point lies within
$$
 O\left(\sqrt{E Q^2/N}\right)
$$
of one of the two ends in horizontal coordinate. The distinct integer heights of these two groups lie within $O(E+(N/Q)\sqrt{E Q^2/N})$ of the corresponding end heights. There are at most
$$
 O(1+\sqrt{NE})=O\left(1+\sqrt{NW\log N/Q}\right)
$$
distinct heights altogether.

Summing over the cells gives, for fixed $s,c$,
$$
 O\left((NQ)^{1/3}+N^{2/3}Q^{1/6}\sqrt{\log N}\right)
 =O\left(N^{1-\varepsilon/6}\sqrt{\log N}\right).
$$
There are three choices for $c$ and $O(\log N)$ choices for $s$, which proves the theorem. $\square$

## 4. Consequences for one infinite path

At a unit contact at step $i$ the absolute state becomes $h_i=i-2$, identical to the fresh start at $i$. At a split contact at step $i$ it becomes $h_i=i$, so $h_{i+1}=i-1$, identical to the fresh start at $i+1$. There is no contact at $i+1$ following a split since $i\ge3$. Thus for any two contacts $i<H$ on a single absolute path, the second is a contact from a diagonal start at $i$ or $i+1$. The theorem bounds the number of contacts at $H\in[N,2N]$ whose preceding contact is within $(3-\varepsilon)\log N$ steps. The other contacts in this interval are separated by more than $(3-\varepsilon)\log N$. Consequently their total count, including the close ones, is at most
$$
 (1/3+o(1))N/\log N.
$$
Indeed, first take a limsup with $\varepsilon$ fixed, then let $\varepsilon$ decrease to zero. This argument bounds the number of close contacts uniformly over all starting integers. It does not force any contact at all.
