# LYH03. All orders at every root for a cycle with any number of leaves on its vertices

Scope: Watanabe, Conjecture 12.11 (rooted, coefficientwise, all orders), NOT the general first-zero covering conjecture. Arbitrary positive independent edge couplings, any cover including disconnected. This extends the weighted undecorated cycle calculation. Watanabe's Corollary 10.6 already proves the weaker first-zero claim for every unicyclic graph. See https://arxiv.org/html/2612.02542v1.

**Theorem.** Let G have core a cycle of length r≥2 (r=2 means two parallel edges), whose only additional vertices are leaves attached to arbitrary core sites, with unbounded multiplicities. In an m-sheet orbit of the cycle monodromy with m≥2, for a core root a we have q_k(H,x)=q_k(G,a) for k<r and strict > for EVERY k≥r. For a leaf the threshold is r+1. Single-sheet orbits give equality always.

**Proof.** Work at real positive h and then take formal series at infinite field in w=sech² h. Write g_X,a=<σ_a>/tanh h. All g_X,a have nonnegative coefficients (Prop. 12.10 / representations (12.6),(12.7) in source); P_G=Z_G/[exp(sum J)(2cosh h)^|G|] has roots 1/π_i with 0<π_i<1, with P_G(0)=1, and all coefficients of P_G^-2 are nonnegative. At least one π_i>0 since G has positive edges (also q_1>0). Hence P_G^-2 has strictly positive coefficients in all orders.

Integrate each leaf exactly. A cycle transfer K for one period is the ordered product along the r cycle vertices of diagonal matrices with entries exp(h_i s)*∏_{l on i}2cosh(h_l+J_l s), each followed by bond matrix (exp(J_e s t)). Thus tr K=Z_G, and tr K^m is the Z in a connected m-sheet orbit. Let y=det K/(tr K)^2. At uniform h, direct multiplication yields
y=C w^r P_G(w)^(-2) ∏_leaves(1+sinh²(J_l) w), C>0,
because 4 cosh(h+J_l)cosh(h−J_l)=4(cosh² h+sinh² J_l), and each core diagonal has e^h e^-h=1. The bond determinants are 2sinh(2J_e)>0. Set B_m(y)=tr K^m/(tr K)^m=∏_{j=1}^{floor(m/2)}(1−a_j y), a_j=4cos²((2j−1)π/(2m)), from the Chebyshev factorization; in particular −B_m'/B_m=Σ a_j/(1−a_j y). This identity is valid with arbitrary fields repeated identically in all periods.

Differentiate log Z_H = m log Z_G + log B_m(y) with respect to the common field at a given core position, holding all other fields fixed; dividing by m is valid because of cyclic symmetry. det K is independent of every core field, so
g_H,a−g_G,a = (2/m) g_G,a y Σ_j a_j/(1−a_j y).
Every factor has nonnegative coefficients, and y has a strictly positive coefficient in every degree ≥r. The leading threshold is therefore exact.

For a leaf l attached to a, conditioning on σ_a gives m_l=A+B m_a, B=[tanh(h+J_l)−tanh(h−J_l)]/2=sinh J_l cosh J_l·w/(1+sinh² J_l w). Subtracting the two graphs and dividing by tanh h, the g-difference for the leaf is B times the core difference. Although B alone has alternating higher coefficients, its denominator cancels precisely its factor in y. In particular y/(1+sinh² J_l w) retains strict positivity in every degree ≥r. The extra w gives the threshold r+1. Disconnected covers decompose according to cycle holonomy; all trees lift trivially. QED.

**Replay**: independent direct spin-subset sums for nonuniform bonds with exp(−2J_e)=2^(−p_e), at each vertex and orders 0 to 22; 437 exact sign comparisons, first strict at precisely core length or core length+1 in all instances. See companion JS. Limitation: replacing a leaf by an arbitrary rooted tree need not preserve numerator positivity. For a 2-edge stem with activities a=e^(−2J_stem), b=e^(−2J_inner), the pinned product after removing (1+z)^4 has coefficient [(1+a)^2 b−4a]/4 in w, negative already at a=b=1/2. This does not refute LT and one may try to absorb the local negative numerator into global P_G^-2.
