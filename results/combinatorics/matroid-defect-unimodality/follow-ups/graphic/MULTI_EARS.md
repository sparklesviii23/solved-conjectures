# Mixed-edge two-spoke attachment formula (classical Hilbert series)

Let K be a connected simple graph. For every edge e choose s_e≥0, and attach s_e new degree-two vertices joined to both endpoints of e; retain e itself. Write s=sum_e s_e. If F is a forest of K, let H^0_{K/F} be the classical derivative Hilbert polynomial of the spanning-tree polynomial after contracting F (discard loops; parallel variables can be kept). Then

    H^0_G(z) = Σ_{F forest of K} (∏_{e∈F} s_e) z^{|F|}(1+z)^{s−|F|} H^0_{K/F}(z).

Terms with any s_e=0 vanish and are omitted before evaluating the power.

Proof. Index new vertices by i, supported on edges e(i). Denote the retained core edges by variables w_e. Let P=P_K. Enumerate spanning trees by their doubled spokes: two doubled spokes over the same edge create a cycle; a set of doubled spokes with distinct supporting edges must be a forest. After taking off degree-one ordinary attachments, core choices correspond exactly to spanning trees containing those forest edges with them removed, hence are encoded by ∂_F P. In variables l_i=x_i+y_i, v_i=x_i−y_i the polynomial equals the following rational presentation of a polynomial:

    (∏_i l_i) P_K(w_e + Σ_{i:e(i)=e} (l_i²−v_i²)/(4l_i) ).

This follows either by the tree enumeration or by expanding the multiaffine P. Changing old w_e to new w_e−Σ_{i:e(i)=e}l_i/4 makes the arguments w_e−Σ_{i:e(i)=e}v_i²/(4l_i). In the resulting polynomial, every l_i has degree ≤1, every v_i degree ≤2, and for each i one has ∂²_(v_i)G=−(1/2)∂_(w_e)∂_(l_i)G. Indeed the terms from a subset of doubled spokes containing i use exactly one factor v_i² and no l_i; those with no double at i supply l_i. Differentiating in w_e kills all terms which have another doubled spoke at e; the surviving terms give exactly the claimed identity. The same identity can also be read from G=l_i A(w'_e)−v_i²∂_e A/4 with ∂²_e A=0.

As differential operators commute, replace every repeated v derivative by a core/leaf pair. Decompose outputs by sign changes v_i→−v_i. In the subspace odd at precisely B use one v derivative per i∈B and none on other i; if e(i), i∈B, fail to be distinct or form a cycle, this gives zero. Otherwise the result, after removing a scalar times ∏_{i∈B} v_i, is the same transformed polynomial for base ∂_F P and s−|B| remaining leaves, with F={e(i):i∈B}; previous support families over F are now inert since ∂_e∂_F P=0 there. Remaining derivatives in this parity sector may be taken to use only l_i and core variables: any further even v derivatives have already been replaced. For each fixed set A of distinguished l derivatives (disjoint from B), evaluation of the v-quotient at v=0 yields (D∂_F P)∏_{i∉A∪B} l_i for core derivative D. The remaining coefficients use only further core derivatives of the same polynomial D∂_F P. Thus kernel and all dependences are visible already at v=0; distinct A have distinct l monomials. Each B contributes z^{|B|}(1+z)^{s−|B|}H^0_{∂_F P}. Finally ∂_F P is the contracted spanning-tree polynomial and a forest F permits ∏_{e∈F}s_e choices of B. QED.

For the mixed exact replay, run from this directory. Build the bundled exact rank engine with
`g++ -O3 -std=c++17 matroid02/search.cpp -lgmpxx -lgmp -o matroid02/search`,
then run `python3 verify_mixed.py`.
