# A matrix condition at every intermediate set

Assume a [minimal scalar equality violation](constant.md), using $c_x$ for the common transfer of an ordinary element, $d_x=w_x c_x$, and $c(S),d(S)$ for sums on sets. The marked plane has three nonzero directions, with $r_i>0$ and $\sum_i r_i=1$. The first two sections below allow signed transfers. The further conclusions use positivity explicitly.

## Two useful uniqueness properties

The linear system on $c$ requiring the three class totals $r_i$ in every upper basis has a unique solution. Likewise the system on $d$ requiring the three class totals in every lower set has a unique solution.

For the second assertion, suppose we can move $d$ along a line of solutions. Fix $c$, varying $w_x=d_x/c_x$. All $c_x$ are nonzero. Move in a direction that reaches a zero weight, stopping at the first one. Throughout the open segment, count weighted incidences between lower sets and intermediate sets of type $i$, multiplying the insertion of $x$ by $c_x$ and taking the product weight of the larger set. Similarly count incidences between that type and upper bases. The class totals and length formulas of the constant-transfer note give
$$
r_i I=(1-r_i)A_i=r_i S.
$$
After division by $S$ these relations determine all normalized masses.

To handle possible loss of rank, let $Z$ be the set of vanishing weights. All of them tend to zero in fixed proportions. Let $q$ be the least number of elements of $Z$ in a basis, including the marks among the available elements. The surviving elements, marks included, span a flat of rank $r-q$. Every basis using $q$ vanishing elements consists of a basis on those surviving elements and a basis on $Z$ modulo their span. Its weight factors accordingly. Divide the four basis masses by the common parameter to power $q$ and pass to the limit. The nonzero leading terms are exactly the weights on the surviving restriction times a common positive factor from the quotient. The same holds for the three middle masses since whether an intermediate set is completed by each mark depends only on the surviving part once the quotient basis is fixed. The displayed identities show the smaller restriction is still a violation at scalar equality, a contradiction. Duality gives the first assertion.

In particular all $r_i,c_x,d_x$ are rational in the case where the joint linear system for these quantities, including $\sum_i r_i=1$, has full column rank.

## An incidence matrix and its Gram matrix

Take any intermediate set $B$ of type $i$. Let $C\subseteq B$ be its unique subset representing $i$ and $T$ the ordinary elements outside the span of $B$. For $x\in T$, use $E_x=B+x$ as an upper basis. Its active coordinates of labels $j,k$ partition $C$, where $i,j,k$ are distinct. Denote the label-$j$ subset by $L_x$ and the label-$i$ group by $P_x$. Thus $P_x\subseteq (B-C)\cup\{x\}$ contains $x$. Define the zero-one matrix $A$ on $T\times C$ by $A_{xy}=\mathbf1_{y\in L_x}$. Then
$$
A c_C=r_j\mathbf1,\qquad A^\top d_T=r_j\mathbf1,
\qquad c(C)=d(T)=1-r_i.
$$
The first equality uses the upper classes. For the second, $B-y$ is a lower set, and adding $x$ gives class $j$ exactly when $E_x-y$ has that class. All insertions of classes $j,k$ are in $T$. In the dual, the middle set is the complement of $B$ in the ordinary elements, exchanging $C,T$ and transposing $A$ after relabeling.

**Gram identity.** Select one representative from each distinct row of $A$, forming a matrix $A_0$. Let $P$ have the same row indices and record membership in $P_x$ on all ordinary coordinates. Then
$$
A_0\operatorname{diag}(c_C) A_0^\top
=(r_j-r_i)\mathbf1\mathbf1^\top+P\operatorname{diag}(c)P^\top. \tag{1}
$$
In particular this identity holds also on the diagonal, where $c(P_x)=r_i$.

For two distinct rows $x,x'$, consider the fundamental circuit $F$ of $x'$ against $E_x$. It contains both $x,x'$. Exchanging them toggles the two labels $j,k$ precisely on $F\cap C$, so $F\cap C=L_x\triangle L_{x'}$. The old active coordinates of label $i$ touched by $F$ are exactly $P_x-P_{x'}$. The $c$-sums on the three touched active labels are equal. Indeed if a circuit touches a row of one active label, pivot there and the touched portions of the other two labels interchange, hence have the same sum by constancy of the label totals. Here at least two active labels are touched. This proves
$$
r_i-c(P_x\cap P_{x'})=c(L_x-L_{x'})=r_j-c(L_x\cap L_{x'}),
$$
as needed. The same calculation applies to distinct columns in the dual with $d$.

## Consequences when all transfers are positive

Now assume $c_x>0$ throughout, equivalently $d_x>0$. Choose $i$ to be the smallest direction. In a violation this smallest direction is unique by the [two equal smaller classes bound](fibers.md).

1. On merging identical rows and identical columns, $A$ becomes a **square invertible matrix**. Indeed (1) is positive definite because $P_x$ has the private coordinate $x$ with positive weight. Thus all distinct rows are linearly independent. The transpose argument shows the same for the columns.
2. Any two distinct rows have a common one and a common zero. This follows from (1) and the analogous identity interchanging $j,k$, since both $r_j,r_k>r_i$. The same holds for columns. Each row or column has both symbols by its two positive class totals. Consequently the merged matrix has order at least six. A row with at most two ones would give one or two columns which some row misses simultaneously, contradicting pairwise row intersection. The same proof applies to zeros, and to columns.
3. For each ordinary element $x$,
$$
0<c_x,d_x\le 1-r_i-\frac{r_jr_k}{r_i}<r_i.
$$
Indeed for a row $x$ the weighted sum $\sum_{x'\in T} d_{x'}c(L_x-L_{x'})$ is $r_jr_k$ by the column totals. Equal rows contribute zero and distinct rows have $c(L_x-L_{x'})\le r_i$ by (1). Thus even the total $d$-weight of all copies of that row satisfies the first upper bound. Each ordinary element can occur in $T$ because it admits an upper deletion of class $i$ by [insertion and deletion rigidity](fibers.md) and $s_x\ne0$. Use the dual for $c$. The strict final inequality is equivalent to $(r_j-r_i)(r_k-r_i)>0$.
4. If the merged matrix has order six, then $r_j=r_k$ and $r_i\ge1/4$. Each merged row and column has exactly three ones. Summing the row total equations on the merged matrix, with weights aggregated on duplicate columns, gives $6r_j=3(1-r_i)$. Invertibility forces each merged column weight to be $(1-r_i)/6$. Fix any row. Its intersections with the other five rows have total size six, so one intersection has size one. Applying (1) to that pair gives $2(1-r_i)/6\le r_i$.

These conditions rule out, under positivity, the scalar candidates with $r_i(1-r_i)\le r_j r_k$. In particular they exclude $(1/5,2/5,2/5)$. Positivity of the transfers in a general smallest violation has not been established here.
