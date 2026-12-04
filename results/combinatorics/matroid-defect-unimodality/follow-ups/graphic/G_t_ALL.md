# A closed classical Hilbert series and unimodal radial defect on the graphic front-loading counterexamples

**Scope.** Put an edge inside each part of the complete bipartite graph K_{2,t} to obtain G_t. For every integer t≥3 the cycle matroid M(G_t) has unimodal radial defect (Sinclair's *revised* Conjecture C on this infinite family). The general conjecture is not settled by this argument. The weighted series used here is Theorem 2 of Chahal and Gupta, https://arxiv.org/html/2611.40575v1#S4 . Their §8 explicitly distinguishes finite checks (4≤t≤16) from the all-t question. The original, withdrawn front-loading conjecture is not the target.

Write s=t−2. With zero binomials outside their usual range and I_j=min{binom(s−1,j),binom(s−1,j−1)}, the claimed formulas are

    H_class(z)=(1+z)^s(1+6z+6z²+z³) + sz(1+z)^(s−1)(1+3z+z²);
    δ_d=binom(s,d−1)+s(I_{d−1}+2 I_{d−2}).

**Proof.** Denote the two distinguished hubs by a,b. The core (the hubs and two distinguished vertices joined by the second added edge) is a K4; its spanning-tree polynomial is P in six edge variables, of which the hub-edge ab has variable w. Set T=∂_w P, the separating two-forest polynomial of the core. The graph contains s additional degree-two vertices with spoke variables x_i,y_i. A spanning tree either uses just one spoke at every ordinary vertex or uses both spokes at a unique ordinary vertex. In the first case one chooses a spanning tree of the core. In the second one chooses a core spanning two-forest separating a from b, and one spoke at each other ordinary vertex. Two double-attached vertices would close a cycle. Thus the basis polynomial of the full graph is

    F=P ∏(x_i+y_i)+T Σ_i x_i y_i ∏_{j≠i}(x_j+y_j).

All invertible linear changes of variables preserve dimensions of spaces of derivatives of a fixed order (chain rule). Put l_i=x_i+y_i and v_i=x_i−y_i; change the old hub variable to w_new−Σ_i l_i/4. The coefficient T of the old hub variable does not depend on w, and all squared common terms cancel, leaving, with P in the new variables,

    F=P L − (1/4)T Σ_i v_i² L_(−i),  L=∏_i l_i, L_(−i)=∏_{j≠i}l_j.

Each variable l_i occurs at most linearly, no two distinct v_i occur together, and ∂²_(v_i)F=−(1/2)∂_w∂_(l_i) F (since ∂_w T=0). So every nonzero monomial differential operator either involves no v derivative, involves one ∂_(v_i), or reduces to one of the former types. Even and i-odd outputs are independent by sign changes in v.

Fix order d. The even component is spanned by D∂_(l_I)F with I⊆[s], ∂_(l_I)=∏_{i∈I}∂_(l_i), and D a core operator of order d−|I|. At v=0 this polynomial is (DP)∏_{i∉I}l_i. Its other terms depend on DT=∂_w(DP), so a fixed I gives a kernel exactly when DP=0. Distinct I give distinct squarefree l-monomials at v=0 and hence yield an internal direct sum. This proves the even contribution (1+z)^s H_P(z).

Odd contributions with one specified i come from
    ∂_(v_i)F=−(1/2) v_i T ∏_{j≠i}l_j.
Derivatives staying in this odd sector cannot differentiate v_i again. Distinct squarefree sets I⊆[s]\{i} give independent l-monomials; each has the core derivative space of T. Thus the i-odd contribution is z(1+z)^(s−1) H_T(z). There are s such sectors.

For completeness H_P=(1,6,6,1): for homogeneous cubics degrees 1 and 2 have equal catalecticant rank by transposition; the six first coordinate derivatives of the K4 tree polynomial are independent. In fact if their linear combination with coefficients c_e is zero, examine coefficients of two-edge forests. For a three-vertex path, the valid completing edges are the three edges incident to the fourth vertex, hence all four vertex sums vanish. For a disjoint two-edge matching {i,j},{k,l}, the four crossing edges have sum zero. Summing all vertex conditions gives total edge sum zero, so opposite edges have opposite coefficients. Writing c_12=A, c_13=B,c_14=C, the vertex equations imply A+B+C=A−B−C=B−A−C=C−A−B=0, hence all vanish. Finally, contracting ab gives T=UV+(U+V)Z with U,V the sums of parallel spokes to the other two core vertices and Z the edge between those vertices. Its rank-three Hessian gives H_T=(1,3,1).

Subtract H_class from Theorem 2 of Chahal–Gupta: even-sector difference z(1+z)^s and odd-sector surplus s[I_(d−1)+2I_(d−2)], proving the formula for δ. The symmetric binomial b_j=binom(s,j) has center s/2, and I_j has the same center since the two binomials in its definition exchange under j↔s−j; it is nondecreasing left of that center and nonincreasing to the right by binomial symmetry and monotonicity (including s=1, when it vanishes). In the coordinate j=d−1, δ_d is the sum of b_j+s I_j centered at s/2 and 2s I_(j−1) centered at s/2+1. Both summands increase weakly up to the smaller center and decrease weakly after the larger center. For s odd the plateaus share a central integer; for s even there is just one undecided comparison, which cannot create a valley. This establishes unimodality for all t≥3. QED.
