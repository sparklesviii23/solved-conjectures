# Small-relation rank via observable site flags

A partial theorem for Bingham et al., arXiv:2610.31785v1, Conjecture 6.1. Only the scalar \(F=P_T(q,1)\) is needed. The rival is unrestricted among caterpillars. Use dec14-caterpillar-separation.md §1 and dec14-caterpillar-root.md §2.

**Theorem.** Let \(m\ge2\) be the number of nonleaf sites in path order, \(b_i=\deg(v_i)-1\), \(R=8\cdot3^{m-1}\), \(D=R(15m+8R)\). Put
\[
 V=\operatorname{span}_{\mathbb Q}\{v=\mathbf1_I-\mathbf1_J: I,J\text{ independent on the path},\ |v\cdot b|\le4D\},\qquad r=\dim V.
\]
I and J may independently be empty. A collision with a nonisomorphic caterpillar implies
\[
                         m\le 2\cdot 3^r-3.
\]
In particular any collision with \(m\ge16\) needs **at least three independent small relations**, and the necessary rank grows without bound with m. The proof gives stronger local criteria even when the bound holds. This is not full Conjecture 6.1.

## 1. All observable linear loads

Use \(x_c=q^c,\ W_c=\sum_{d\ne c}x_d\), \(c=0,1,2,3\), and let \(\ell_i=b_i-1+[i\text{ an endpoint}]\) count ordinary leaf attachments. A proper coloring X of the nonleaf path carries weight \(\prod_i x_{X_i} W_{X_i}^{\ell_i}\). Write \(b'\) for an equal-F rival. By separation §1 both paths have m sites and all indexed terms of the equality group into matched components, each with exact equality of the two subsums. In any component the four class sums of b and \(b'\) are respectively within \(2D\). Each component has both sides, by positivity.

Let \(U=V^\perp\). For each independent rival set I choose an original independent set J with \(|b'(I)-b(J)|\le2D\); it exists by giving I a color to itself and coloring the outside bipartitely with two other colors. The map \(\phi_w(I)=w(J)\) is independent of the choice for every \(w\in U\), since two choices differ by a generator of V. In particular \(\phi_w(\varnothing)=0\). For each proper rival coloring these decoded values are the original color sums of w in the component, hence their sum is \(\sum_i w_i\). Comparing one color on I with two colors on a partition of I while retaining the two other colors on the outside shows additivity. Thus \(w'=Tw\), where T is the fixed zero-one matrix with row i the incidence vector of the choice for \(\{i\}\).

Consequently \(\sum_i w'_i=\sum_i w_i\). The two generating functions agree refined by **all** color sums of w and \(w'\) simultaneously for \(w\in U\), by grouping the component identities. We may multiply site weights by arbitrary positive fugacities raised to those loads (a basis suffices) and preserve equality; the resulting weights still factor by site.

At \(q=1\) without fugacities this is distributional equality under uniform proper colorings. For one color c write \(Z_i=\mathbf1_{X_i=c}\), put \(\rho=-1/3\), and use normalized covariance
\[
  \frac{16}{3}\operatorname{Cov}(Z_i,Z_j)=\rho^{|i-j|}.
\]
This follows by the uniform initial color and the uniform transition among three different colors. T is injective on U: any nonzero w has a nonzero color sum in a coloring with that color used just at a nonzero entry.

## 2. Visible site classes

Choose the r basis vectors of V among the generators. The column of site i is its signature \(\sigma_i\in\{-1,0,1\}^r\). Call every site of zero signature visible, and group nonzero signatures up to sign. Every member of a group of size at least three is also called visible. A visible site will be transported to a specified site of the rival with exactly the same conditional color weights.

For zero signature \(e_i\in U\), where \(e_i\) is the coordinate unit vector. Then \(T e_i\) is a unit vector since it is integral, nonnegative and has sum one.

For equal signatures, \(e_i-e_j\in U\) maps to a difference \(e_p-e_s\) of unit vectors, with \(|p-s|=|i-j|\). In fact every independent set in the rival has sum in \(\{0,\pm1\}\) on its image, since each independent set occurs as an entire color class. All positive entries must be ones on a clique, likewise the negatives. The total is zero and the image is nonzero. If there were two adjacent positive ones and two adjacent negative ones, the normalized variance would be
\[
            8/3-2(1+\rho)^2\rho^g
\]
where \(g\ge1\) is the distance between the two disjoint adjacent pairs. This differs from \(8/3\), and is at least \(8/3-8/81\), whereas the required value \(2(1-\rho^{|i-j|})\) is \(8/3\) for distance one and at most \(2(1+1/27)\) otherwise. Thus there is a single difference, and the distinct powers give the distance. For opposite signatures \(e_i+e_j\in U\) maps to a nonnegative integral vector of sum two. A doubled unit has normalized variance four, impossible since \(2(1+\rho^{|i-j|})<4\); again the two sites and their distance follow.

For any triple of the same nonzero signature up to sign, the three images give a common isometric embedding of the triple. If i,j have the same sign and k has the opposite sign, the images of \(e_i+e_k,e_j+e_k\) share exactly one site, by their difference. That common site represents k and the other two represent i and j in order. If all signs are the same, addition of the images of \(e_i-e_j\) and \(e_j-e_k\) gives the image of \(e_i-e_k\); exactly one opposite pair cancels, giving a common embedding with one possible simultaneous sign reversal on differences.

The reversal of signs is impossible. Under uniform proper coloring, the load \(e_i+e_j-2e_k\) at color c is strictly more likely to be \(-2\) than \(+2\). The excess probability is
\[
   \tfrac14-\sum_{\{u,v\}\subset\{i,j,k\}}\Pr(Z_u=Z_v=1)
                    +2\Pr(Z_i=Z_j=Z_k=1)>0 .
\]
Each pair probability is at most \(1/12\), equality only for distance two, and not all three distances equal two. The same strict sign holds in the rival for any three distinct sites.

## 3. Completing flags, including joint alignment

The loads of the triple now identify the actual colors site by site whenever the triple is not constant. Indeed a nonzero difference fixes ordered colors, and either sums or differences with a known color give the others. In a mixed-sign triple the sum of two equal color indicators also identifies that color, so constant triples are identified as well. These observations apply on both paths and match exactly. For all-positive-sign (or all-negative-sign) triples it remains to recover the four constant-color weights.

Order a triple along the original path as \(i<j<k\); the matched triple has the same middle by distance preservation, allowing reflection. For arbitrary positive q and arbitrary positive load fugacities, the array of weights with the middle fixed to color d has rank at most one in the two outer colors: cutting at j makes the two sides independent, with the weight of j fixed. If any gap is one, the constant entry is zero. Otherwise each gap is at least two, so every triple is possible. Thus the missing \((d,d)\) entry in this matrix is the product of \((c,d)\) and \((d,e)\) divided by \((c,e)\), for any \(c,e\ne d\). This completes the triple, and in particular proves equality of a single visible site flag, still refined by all the loads: equality for every positive fugacity implies coefficient equality for integer basis loads (choose an integral basis over the rationals and clear any Laurent monomials).

Choose for each visible site an arbitrary witness triple if needed. The transported site does not depend on that choice, and distances between visible sites are correct, as follows. Start with the flag of any one visible site h. A zero-signature site or any member of a mixed-sign triple has its color already observable from the loads, so its distance to h follows by covariance. For a same-sign triple \(i,j,k\), covariances of h with its differences give
\[
             \rho^{|h-i|}-\rho^{|h-j|},
\]
and likewise for the other ordered pairs, identically on both paths. Each nonzero difference determines the ordered exponents: its 3-adic valuation is minus the larger exponent, and the residue after multiplying by that power of \(-3\) determines which exponent was larger. For each of the three sites another one has a different distance to h, since there are at most two positions at any distance. Thus all three distances follow. This applies also with h one of those sites, so repeated assignments to a site necessarily agree; different visible sites have different images.

For any two visible sites h and i, their joint color weights therefore agree. Indeed take the single h flag refined by the loads; if i is not immediately identified, take its same-sign witness triple. The previous completion applies with \(X_h\) fixed. If h belongs to the triple, the constant case is already determined by its color and contrasts on both sides. Otherwise if the constant triple is incompatible with the prescribed h color, it is incompatible on both paths since all relevant distances agree. These are precisely conflicting prescriptions on adjacent vertices. If compatible, use the rank-one formula with both changed outer colors chosen different from d and from the prescribed h color. All three supporting entries are positive: a partial coloring of a path with no adjacent equal prescribed colors extends to a proper four-coloring. Conditioning on h does not affect factorization upon fixing the middle.

## 4. Cutting and counting

Two adjacent visible sites imply isomorphism. Their joint unnormalized weight for \(c\ne d\) factors as \(L_c R_d\), where the two rooted fragments after deleting that edge have their root colors fixed, including the root's own factor. The corresponding sites in the rival are adjacent. All entries of both factors are positive at positive q; using a third color d to compare two c values recovers the left projective vector, and likewise the right vector. Divide off \(x_c\) or \(x_d\) respectively and apply the projective rooted injectivity of root §2 over \(\mathbb Q(q)\). Both fragments are recovered in order, since the original outermost site of each has a positive leaf count. This proves isomorphism.

Even one visible original endpoint suffices. Its transported site must itself be an endpoint. To see this put \(q=1+3z\), divide out one factor 3 for each actual leaf, and reduce modulo 3. A fixed site color vector has entries \(x_c(W_c/3)^{\ell_i}\) times one exclusion vector G for each nonempty side of the path (normalized by its own leaf factors). By root §2 each such G reduced modulo 3 has its 1- and 2-coordinates with opposite nonzero leading coefficients of the same z-degree: at the outer positive leaf run this follows by Frobenius on \((1\pm z)^a-1\), and every subsequent two-by-two matrix has constant part \(-I\). The site diagonal factors all have constant term one. Thus an endpoint has opposite leading coefficients in coordinates 1 and 2, while an interior site has equal nonzero leading coefficients there. Both paths have the same number of leaves. The exact endpoint flag, divided by \(x_c\), then identifies the entire rooted path by the same injectivity theorem.

Finally there are \((3^r-1)/2\) possible nonzero signature classes up to sign. Each invisible class has at most two sites, so the number l of invisible sites is at most \(3^r-1\). In a nonisomorphic collision both endpoints must be invisible and all visible sites must be pairwise nonadjacent. At most \(l-1\) visible sites fit between the l invisible ones. Consequently \(m\le2l-1\le2\cdot3^r-3\), as claimed.
