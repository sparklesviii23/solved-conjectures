# Log-concavity with a local parallel-class count

This strengthens the spanning-list inequality in [finite-lifts.md](finite-lifts.md). Its finite form applies to arbitrary matroids. We vary the total signed transfer prescribed at each clique, using the balancing method of [McBee, Sections 1–3](https://hexagonmath.org/pdf/2612.01434v1).

## Independent sets

Give the elements of a matroid positive weights. For a set $X$ write $w_X$ for their product and let $J_s$ sum $w_X$ over independent $s$-sets. For each independent $(s-1)$-set $X$ let $d_X$ count the nonloop parallel classes of the contraction by $X$. If $1\le s<\operatorname{rank}(M)$, then $d_X\ge2$ and
$$
J_s^2\ \ge\ \frac{s+1}{s}\,J_{s+1}\sum_{X:\,|X|=s-1\,\mathrm{independent}}
w_X\frac{d_X}{d_X-1}. \tag{1}
$$
In particular one retains the individual counts even when only some of the contractions have few parallel classes.

Write $L=J_{s+1}$ and $H=\sum_X w_X d_X/(d_X-1)$. Use the three consecutive levels of independent sets $X,B,E$ of sizes $s-1,s,s+1$. Prescribe
$$
\sum_{x:\,X+x\,\mathrm{independent}}w_x\alpha_{Xx}=a_X=\frac L H\frac{d_X}{d_X-1},
\qquad
\sum_{y\in E}\beta_{Ey}=1.
$$
The weighted totals agree, $\sum_X w_X a_X=L=\sum_E w_E$. For any $\lambda>0$ we can take signed transfers with
$$
\alpha_{Xx}=h_X-h_{X+x},\qquad
\beta_{Ey}=\lambda(h_{E-y}-h_E),\qquad
W_B:=\sum_{x\in B}\alpha_{B-x,x}=\sum_{y:\,B+y\,\mathrm{independent}}w_y\beta_{B+y,y}. \tag{2}
$$

To see this, treat only the $h_B$ as unknowns. The prescribed totals determine $h_X,h_E$ by a weighted mean plus $a_X/\sum_x w_x$ and an ordinary mean minus $1/(\lambda(s+1))$, respectively. Substitute them in the balance equations and multiply the equation for $B$ by $w_B$. The operator, up to overall sign, is the sum of the matrices of the within-clique variance forms
$$
\sum_X w_X\sum_x w_x(h_{X+x}-\bar h_X)^2
+\lambda\sum_E w_E\sum_{y\in E}(h_{E-y}-\bar h_E)^2,
$$
where bars denote the corresponding means alone. Its kernel is the constant vectors, since the independent $s$-sets are the bases of the rank-$s$ truncation and adjacent bases lie in a common $X$-clique. The constant term sums to zero by the equality of weighted totals. This proves solvability by symmetry.

Since $\sum_B w_B W_B=L$, Cauchy–Schwarz gives
$$L^2/J_s\le\sum_B w_B W_B^2.$$
Expand each square as the product of the two expressions in (2). For $E=X+x+y$ the two terms, divided by $w_E$, are
$$
\alpha_{Xx}\beta_{Ey}+\alpha_{Xy}\beta_{Ex}
=\lambda\alpha_{Xx}\alpha_{Xy}
 +\lambda^{-1}\beta_{Ex}\beta_{Ey}
 -\lambda^{-1}(\lambda\alpha_{Xx}-\beta_{Ex})^2.
$$
Indeed $\lambda\alpha_{Xx}-\beta_{Ex}=\lambda\alpha_{Xy}-\beta_{Ey}$ by (2). At $X$ the allowed pairs are exactly those in different nonloop parallel classes of $M/X$. At $E$ every deletion pair is allowed. Grouping by the respective classes and applying Cauchy–Schwarz to their signed totals gives
$$
\sum_B w_B W_B^2
\le\frac\lambda2\sum_X w_X a_X^2(1-1/d_X)
 +\frac1{2\lambda}\sum_E w_E\frac{s}{s+1}
=\frac\lambda2\frac{L^2}{H}+\frac1{2\lambda}\frac{s L}{s+1}.
$$
Minimizing over $\lambda>0$ proves (1).

## Spanning lists

Take a matroid of rank $k\ge1$. Let $V_j$ be the sum of product weights over ordered spanning lists of length $k+j$ divided by $(k+j)!$. In a list $E$ treat different occurrences as distinct parallel copies. Let $d(E)$ count the nonloop parallel classes of the dual of the matroid restricted to these occurrences. In a vector representation this is the number of distinct nonzero lines determined by the coordinate functionals on the relation space. Indeed a matrix with rows a basis of that space represents the dual. For $j\ge1$,
$$
V_j^2\ \ge\ V_{j-1}
\frac1{(k+j+1)!}\sum_{E:\,\mathrm{spanning},\, |E|=k+j+1}
w_E\frac{d(E)}{d(E)-1}. \tag{3}
$$

First take spanning sets without repetition in an $n$-element matroid and set $s=n-k-j\ge1$. Apply (1) to the dual with reciprocal weights. Complements of its independent sets are spanning sets of the original matroid. The local contraction in the dual is precisely the dual of a restriction to a spanning $(k+j+1)$-set. Multiplication by the square of the product of all weights gives the set version of (3) with the extra factor $(s+1)/s$ on the right.

Now replace each element by $N$ parallel copies with weight divided by $N$ and take $N\to\infty$. A fixed multiplicity $m$ across copies contributes a factor $\binom Nm N^{-m}\to 1/m!$. The count $d(E)$ depends only on the list of original elements up to reordering. The extra factor tends to one, proving (3).

For a representation over $\mathbb F_q$ the relation space has dimension $j+1$, so $d(E)\le(q^{j+1}-1)/(q-1)$. Substitution recovers (2) of [finite-lifts.md](finite-lifts.md). At $j=1$ over the binary field, write $D$ for the portion of $V_2$ carried by lists with two disjoint nonempty cycles. Such lists have $d(E)=2$, and the other lists have $d(E)=3$. Indeed two disjoint cycles give a basis of the relation space with no coordinate of type $11$, and conversely two functional directions can be taken to be the coordinate axes. Thus
$$
V_1^2\ge B\left(\tfrac32 V_2+\tfrac12 D\right).
$$
Here $B=V_0$. The extra term can be sharp even when positive. For $k$ independent points of weights $w_1,\ldots,w_k$, put $W=\sum w_i$. Then $V_1/B=W/2$, $D/B=\sum_{i<j} w_i w_j/4$ and $(V_2-D)/B=\sum_i w_i^2/6$, giving equality.

This is a statement on spanning counts. An upper bound for the marked odds ratio on arbitrary biased lifts still requires control of the simultaneous values of the two lift bits.
