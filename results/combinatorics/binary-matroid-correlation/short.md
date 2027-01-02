# Binary correlation for short ordinary circuits

**Theorem.** Let $e,f$ be any two marked elements of a weighted binary matroid. If every circuit after deleting $e,f$ has size at most four, then $7IS\le8PQ$. Here $I,P,Q,S$ are the basis weights for both marks, just $e$, just $f$, and neither, with unit mark weights. The choice of mark weights does not affect the inequality. The bound is sharp by the four-leg example in [the certificate notes](small-ranks.md).

The statement also holds if every cocircuit after contracting the marks has size at most four, by duality. There is no restriction on the rank or corank. The proof uses the designated spike inequality and the rank-four bound from the certificate notes. It does not use a general correlation bound from a preprint.

A second sufficient test involves active coordinates. Suppose $S>0$ and every member of every ordinary basis occurs in at least one of the two binary representations of $e,f$ in that basis. The circuit condition follows. Indeed if a circuit had length at least five, omit one element and extend the rest to a basis. Two of those remaining circuit elements have identical nonzero two-bit coefficients in the marks. Exchange one of these two for the omitted element. The coefficients at the other are now zero, a contradiction.

## 1. Reduction to leg pairs

Assume $I,S>0$. Delete ordinary loops and coalesce ordinary parallel copies by adding weights. If the ordinary configuration splits into direct summands, project both marks onto each summand. It suffices to prove the inequality there for the projected marks. To see this, write $I_j,P_j,Q_j,S_j$ for the local masses. The masses for neither and for just one mark satisfy
$$
S=\prod_j S_j,\qquad P/S=\sum_j P_j/S_j,\qquad Q/S=\sum_j Q_j/S_j.
$$
With two marks either one summand has a rank deficit of two, or two have a deficit of one each. In the latter case the two marks must have nonzero determinant on the two quotient lines, so at least one of the two assignments of marks to summands completes both. Therefore
$$
I/S\le\sum_j I_j/S_j+\sum_{j\ne k} P_jQ_k/(S_j S_k).
$$
The local inequalities imply the result. Projected marks that are loops or parallel cause no difficulty since $I_j=0$ then.

A simple connected ordinary binary matroid of rank at least five whose circuits have length at most four has the following form. In a basis $z,u_1,\ldots,u_k$ it consists of all the pairs $u_i,u_i+z$ and possibly the central point $z$. Here and below a displayed vector basis may contain a vector absent from the ground set.

For a proof take any ordinary basis. Regard its members as coordinate vectors. Each nonbasis column has support of size two or three. For distinct intersecting supports $A,B$, their two columns and the coordinates of $A\mathbin{\triangle} B$ form a circuit, since neither column alone is spanned by the symmetric difference. Thus $|A\mathbin{\triangle} B|\le2$. The support hypergraph on the basis is connected, since separation would give a direct sum.

If triples occur, intersecting triples share two coordinates. Intersection on the triples is transitive, since two disjoint triples cannot both meet a third in two points. Any pair meeting a triple must lie inside it. Consequently pairs cannot link two disjoint triple families or introduce a new coordinate outside the family. All triples meet pairwise and together cover the basis. A family of such triples covering at least five points has a common pair. Indeed take two triples $abc,abd$. A third missing the common pair would contain $cd$ and one of $a,b$, ruling out any triple using a new point. The only possible support of size two is then the common pair $ab$. Use $z=a+b$, one leg $a,b$, and the other legs $u,u+z$ for the remaining basis vectors $u$.

If there are no triples, the support graph has no simple path of three edges. Otherwise the three corresponding columns and the two endpoint coordinates form a circuit of size five. A connected graph on at least five vertices with no such path is a star. Its center gives $z$ and its outer coordinates give the remaining legs. This proves the claimed structure. For rank at most four we use the sharp $9/8$ certificate.

## 2. Arbitrary marks against the leg pairs

Write the marks in coordinates $z,u_1,\ldots,u_k$. Group the legs according to the two coefficients of $u_i$, using $A=(1,0)$, $B=(0,1)$, $C=(1,1)$ and an inactive group $(0,0)$. Write $\epsilon_e,\epsilon_f$ for the two central bits.

For a leg with weights $a_i,b_i$ on $u_i,u_i+z$, put
$$
s_i=a_i+b_i,\qquad h_i=a_i b_i/s_i^2,\qquad p_i=(a_i-b_i)/s_i.
$$
Divide all masses by $\prod_i s_i$. With $w$ the weight of the optional central point, zero if absent, define
$$
W=w+\sum_i s_i h_i,\qquad
X_J=\sum_{i\in J}1/s_i,\quad F_J=\sum_{i\in J}h_i,\quad d_J=W X_J-F_J
$$
for $J=A,B,C$. The sum in $W$ includes the inactive legs. Define the signed biases
$$
a=(-1)^{\epsilon_e}\prod_{i\in A}p_i,\qquad
b=(-1)^{\epsilon_f}\prod_{i\in B}p_i,\qquad c=\prod_{i\in C}p_i.
$$
Empty products equal one. Put
$$
O_A=(1-bc)/2,\qquad O_B=(1-ac)/2,\qquad O_C=(1-ab)/2.
$$
After independent choices from the legs with probabilities proportional to their weights, these are the probabilities that $f,e,e+f$, respectively, have a nonzero central residue on eliminating the leg coordinates.

The normalized masses are
$$
\begin{aligned}
S&=W,\\
P&=d_A+d_C+O_B,\qquad Q=d_B+d_C+O_A,\\
I&=\sum_{J<K}(WX_J X_K-F_J X_K-F_K X_J)
       +\sum_J X_J O_J .
\end{aligned}
$$
Here $J,K$ range over $A,B,C$. Without marks, one takes every leg and supplies the central direction by doubling one leg or taking $z$. With only $e$, one either takes a transversal with nonzero residue, or omits a leg in $A$ or $C$ and supplies the central direction elsewhere. For both marks, two missing legs must have distinct nonzero labels if the central direction is supplied separately. Excluding those two legs as sources of the central direction gives the two subtractions. If one leg in $J$ is missing, the combination of marks cancelling its coefficient must give a nonzero central residue. It involves only legs outside $J$, which accounts for $O_J$. These cases also explain why the same formulas apply to empty groups.

## 3. A binary parity identity

Write $p_A^*=a,p_B^*=b,p_C^*=c$ and set
$$
H_J=\frac{1-(p_J^*)^2}{4},\quad L_J=\frac{1-|p_J^*|}{2},
\quad \delta_J=F_J-H_J.
$$
Define $r_A=(b-c)/2$, $r_B=(a-c)/2$, $r_C=(a-b)/2$ and $k_0=(1+ab-ac-bc)/4$. Direct expansion gives
$$
PQ-IS=(d_C+k_0)^2+\sum_{J<K}\delta_J\delta_K
       -\sum_J\delta_J r_J^2. \tag{1}
$$
For example $O_A-H_B-H_C=r_A^2$ and likewise cyclically, while $O_A+O_B-O_C=2k_0$. These give the linear terms in the expansion about $F_J=H_J$. The constant term follows by multiplying out the three biases.

For every group,
$$
0\le \delta_J\le d_J^2,
\qquad
\delta_J\le L_J^2+\frac{d_J+L_J}{7}. \tag{2}
$$
Indeed $4H_J=1-\prod_{i\in J}(1-4h_i)$. The first two union bounds give
$$
0\le\delta_J\le4\sum_{i<j\in J} h_i h_j
\le\left(2\sum_{i<j\in J}\sqrt{h_i h_j}\right)^2\le d_J^2,
$$
where $d_J\ge2\sum_{i<j\in J}\sqrt{h_i h_j}$ by Cauchy–Schwarz. For the other bound the designated spike inequality applied only to these legs gives
$$X_J\sum_{i\in J}s_i h_i+8L_J\ge8F_J.$$
Choose the sign of the central bit giving the smaller residue probability. For zero or one leg the inequality follows directly from $H_J=L_J(1-L_J)$. Since $W$ is at least the sum restricted to $J$, this yields $d_J+8L_J\ge7F_J$ and hence (2).

## 4. Paying for the negative terms

The $C$ term in (1) is covered by $d_C^2$, since $|r_C|\le1$. For the other two put $v_J=\min(\delta_J,L_J^2)$. We will use two elementary bounds.
$$
\begin{aligned}
v_A r_A^2+v_B r_B^2&\le k_0^2+v_Av_B,\\
L_A r_A^2+L_B r_B^2&\le O_AO_B.
\end{aligned} \tag{3}
$$

To see the first bound, take independent random signs of means $a,b,c$. Then $k_0$ is the probability that the first two signs both differ from the third. Given the third sign, the conditional mismatch probabilities of the first and second are respectively at least $L_A,L_B$, with means $O_B,O_A$. Thus
$$k_0\ge L_A O_A+L_B O_B-L_A L_B\ge0$$
by expanding the product of their excesses over these lower bounds. Squaring gives
$$k_0^2\ge L_A^2 O_A^2+L_B^2 O_B^2-L_A^2 L_B^2,$$
since the excess is $2L_A L_B(O_A-L_B)(O_B-L_A)\ge0$. Also $k_0\ge L_A O_A,L_B O_B$. As $|r_A|\le O_A$ and $|r_B|\le O_B$ by $|b-c|\le1-bc$ and its counterpart, this verifies the first inequality of (3) at the four corners of the rectangle $0\le v_J\le L_J^2$. The slack is affine in each variable separately, so the bound holds throughout.

For the second inequality it suffices to show $L_A O_A^2+L_B O_B^2\le O_AO_B$. For positive $L_A,L_B$ put $y=O_A/O_B$. The bounds on each mismatch probability give
$$\frac{L_B}{1-L_A}\le y\le\frac{1-L_B}{L_A}.$$
At both endpoints $L_Ay+L_B/y\le1$ because $L_A+L_B\le1$. Convexity gives the same inside, and continuity handles zero values.

Finally, by (2) and (3),
$$
\begin{aligned}
7\big((\delta_A-v_A)r_A^2+(\delta_B-v_B)r_B^2\big)
&\le d_A O_A+d_B O_B+O_AO_B\\
&\le PQ.
\end{aligned}
$$
Using the first inequality of (3) and $v_Av_B\le\delta_A\delta_B$ in (1) now gives $PQ-IS\ge-PQ/7$, proving the theorem.

Run `python3 -IS short_check.py` for an exact finite check. The program compares the normalized formulas to direct binary span counts and tests the parity identity for 42,192 choices of marks and weights on one through six legs, with and without the central column.
