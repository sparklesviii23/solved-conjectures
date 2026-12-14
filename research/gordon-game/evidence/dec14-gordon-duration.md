# Gordon game: a deterministic strategy to prevent early termination

**Result.** For all sufficiently large primes p, either designated player can force the path to contain at least ⌊.51p⌋ legal moves, regardless of the other player's choices. This is a lower bound on duration, **not** a resolution of Isbell's conjecture. In fact the proof needs only a cyclic group of sufficiently large order. The point is a uniform choice invariant stronger than counting unused steps and destinations separately.

## 1. Signed board

Include 0 in the used increment set T, and let P be the negatives of all visited positions including 0. They have equal size t after t−1 moves. Write k for the negative of the current position. A legal move is a new increment d outside T and a new value y=k−d outside P. Insert d into T and y into P, and replace k by y. Put
\[
 J_z=\#\{(d,y)\in T\times P:d+y=z\}.
\]
The number of legal choices is \(m=p-2t+J_k\). The counts \(J_z\) never decrease, and a single move increments them by at most two, except the expression \([z-d\in P]+[z-y\in T]+[z=k]\) could a priori reach three; at \(z=k\) the first two indicators vanish.

Our designated player maintains the following integer observables:
* all p quantities \(J_z\);
* for \(M=T,P\) and nonzero δ, the sizes \(U_\delta(M)=|M+\{0,\delta,2\delta,3\delta,4\delta,5\delta\}|\).

The key bounds, asserted just before each of that player's moves with \(x=t/p\le .43\), are
\[
 U_\delta(M)\ge p h(x)-o(p),\qquad J_z\ge p j(x)-o(p),
\]
uniformly in the opponent, where
\[
 h(x)=\tfrac32(1-x-(1-x)^3),\quad
 b(x)=\tfrac{h(x)-x}{5}=\tfrac{4x-9x^2+3x^3}{10},\quad
 j(x)=\tfrac{3x^2+2x^3-9x^4}{20}.
\]

## 2. A deterministic choice rule

Whenever the designated player moves, compute for each observable i the mean \(\mu_i\) of its increments over the m legal choices at this turn. With \(Z_i\) initially zero, add to it the actual increment minus this mean at each of the designated player's turns only. Choose a legal move that minimizes the resulting potential
\[
 \sum_i (\exp(\eta Z_i)+\exp(-\eta Z_i)),\qquad
 \eta=\sqrt{\log(6p)/(36p)}.
\]
The estimates here concern only t≤.43p, when there are legal options by \(m\ge p-2t\). For a uniformly random legal step the expected next potential is at most \(\exp(36\eta^2)\) times its current value: the centered increments have mean 0 and magnitude at most 6, and \(e^a\le 1+a+a^2\) for \(|a|\le1\). The chosen minimum does at least as well. The initial potential is at most \(6p\), and there are fewer than p turns. Thus \(|Z_i|\le12\sqrt{p\log(6p)}\). In particular the sum of actual increments minus means on any interval of this player's turns is bounded below by \(-R\), \(R=24\sqrt{p\log(6p)}=o(p)\). This is simultaneous over all observables, without any assumption on the opponent.

We use repeatedly the following comparison. On the designated turns t advances in steps of two, starting at 1 or 2. Let G be a nondecreasing observable and g a fixed smooth function on [0,.43], \(g(0)=0\). If whenever \(G\le p g(x)\) its conditional mean increment is at least \(2g'(x)-O(R/p)\), then \(G\ge p g(x)-O(R)\) at all those turns. Indeed, at a first crossing from above the deficit is O(1), since G cannot decrease and the target changes by O(1). The initial deficit is also O(1). On any ensuing interval below target the mean increments sum to at least the target change minus \(O(R)\), by a uniform Taylor remainder of \(O(1/p)\) per turn. The discrepancy bound costs at most another R, and the opponent's moves cannot decrease G. This proves the comparison.

## 3. Boundary growth

For fixed M, δ let U denote the corresponding observable. Sum the potential increments of U over all elements one might insert into M. For δ of order at least six, each point outside the current six-term neighborhood contributes exactly six, one for each distinct potential insertion. All nonzero δ for prime p>5 satisfy this. At most t possible new elements outside M are forbidden by the other set. Each costs at most six in the sum. The legal choices are distinct in either coordinate and \(m\le p-t\). Hence
\[
 \mu_U\ge 6\frac{p-U-t}{p-t},
\]
using nonnegativity when the numerator is negative. Since \(h'=3(1-h/(1-x))\), comparison proves \(U\ge p h(x)-O(R)\).

Let \(B_\delta(M)=|\{u\in M:u+\delta\notin M\}|\). Each additional translate in the six-term union contributes at most \(B_\delta(M)\) new elements, so
\[
 B_\delta(M)\ge (U-t)/5\ge p b(x)-O(R).
\]

## 4. Simultaneous representation growth

Fix z. At a turn with \(\delta=k-z\ne0\), each \(u\in P\) with \(u+\delta\notin P\) would provide a legal move \(d=z-u,\ y=u+\delta\), contributing one unit to \(J_z\), unless \(z-u\in T\). At most \(J_z\) elements fail this test. Interchanging T and P gives the other indicator in the exact increment formula; if both tests succeed for the same legal pair they give two genuine contributions. Thus
\[
 m\mu_{J_z}\ge B_\delta(P)+B_\delta(T)-2J_z .
\]
Moreover \(J_k-J_z\le\min(B_\delta(P),B_\delta(T))\): for a fixed first coordinate, a representation gained when shifting the sum by δ requires a second coordinate newly in P, and conversely by symmetry. Set \(u=J_z/p\) and \(B=\min(B_\delta(P),B_\delta(T))/p\). From the formula for m,
\[
 \mu_{J_z}\ge \max\left(0,\frac{2(B-u)}{1-2x+u+B}\right).
\]
The right side increases with B and decreases with u, with derivatives bounded on the relevant nonnegative domain because \(1-2x\ge .14\). If \(u\le j(x)\), it is at least
\[
 2\frac{b(x)-j(x)}{1-2x+j(x)+b(x)}-O(R/p)\ \ge\ 2j'(x)-O(R/p).
\]
The last polynomial inequality is verified below. For δ=0 each legal choice increases \(J_z\) by exactly one, also sufficient because \(2j'(x)\le1\). Comparison proves the asserted \(J_z\) bound.

For the polynomial check let \(Q(x)=[b-j-(1-2x+b+j)j']/x\), with its removable value at zero. Substituting \(x=43v/(100(1+v))\) gives \(10^{14}(1+v)^6Q(x)\) with coefficient list in ascending powers
\[
 (10000000000000,\ 22590000000000,\ 12965450000000,\
 7476422500000,\ 15972468165000,\ 9684391017650,\ 300864945681).
\]
All entries are positive. This proves the inequality on the specified interval, including its endpoint by continuity.

## 5. Duration

At the last designated turn before .43p, we have \(J_z\ge p j(.43)-O(R)\) simultaneously for all z. Now \(j(.43)=40602191/2000000000>.0203\). The counts remain at least this large thereafter. Thus \(m=p-2t+J_k>0\) at every turn up to \(t\le .51p+1\) for all sufficiently large p, as asserted. The established margin is uniform and no distributional assumption about the opponent has been made.

The same conclusion applies to general cyclic groups of sufficiently large order: simply omit from the boundary potential those nonzero δ whose order is below six. There are at most \(1+2+3+4+5=15\) exceptional δ including zero. For each fixed z the exceptional turns \(k-z=\delta\) occur at most 15 times, because k ranges over distinct visited labels. They cost O(1) instead of O(R) in the comparison of §4 and do not change the conclusion.
