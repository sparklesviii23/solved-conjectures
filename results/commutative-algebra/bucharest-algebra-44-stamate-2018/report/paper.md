# Uniform integer parameters and the minimal resolution for four generators

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/commutative-algebra/bucharest-algebra-44-stamate-2018/report) · Proposed proof

## Abstract

Four-generated nearly Gorenstein numerical semigroups are described by a finite collection of integer templates. The proposed parametrization bounds the number of parameters independently of the multiplicity. On each branch integer equalities, inequalities and greatest common divisors test admissibility. A construction of graded differentials followed by explicit cancellation gives the minimal free resolution.

## Introduction

### The problem

Four generators give a compact description of a numerical semigroup, but the relations between them can vary widely. Integer parameters describe which choices are nearly Gorenstein. The construction then gives the matrices in a minimal free resolution and explains how redundant terms are removed.

### Method

A bound on the number of generators alone does not give a list of the possible relations. Rectangular sets of divisors provide coordinates for the parameter tests. The cancellation step removes unit entries from the graded differential matrices.

## Scope and main result

[Stamate, Problem 9.8](https://arxiv.org/abs/1801.00153) asks for a parametrization of the four-generated nearly Gorenstein numerical semigroups and a description of their minimal resolutions. The following gives a finite collection of integer templates with a **uniform bound on the number of parameters**, independent of multiplicity. On each branch the generator formulas and parameter tests use integer arithmetic, gcd, equalities and inequalities. One can expand all branches by sorting endpoints and selecting witnesses in the bounded lists. The construction also gives every graded differential over any field by a uniform formula.

The main feature is that, after a suitable permutation of three generators, the set of normal monomials for an Artinian reduction is a union of at most **33 boxes** with a common lower corner. There are at most **70** initial binomials in the resolution algorithm, for every multiplicity. The bounds are deliberately generous. This gives another way to classify the semigroups without assuming exhaustiveness of the five named families in the [earlier computations](https://github.com/sparklesviii23/solved-conjectures/blob/main/results/commutative-algebra/bucharest-algebra-44-stamate-2018/answer.md).

The argument uses [Moscariello–Strazzanti, Proposition 1.1 and Theorem 2.4](https://arxiv.org/pdf/2003.05391): every four-generated nearly Gorenstein numerical semigroup has type \(t\le3\), and the numerical criterion is that for each generator \(g\) there is a pseudo-Frobenius number \(f_g\) with \(g+f_g-f\in H\) for every pseudo-Frobenius number \(f\). The box construction itself works for any four-generated monoid of bounded type.

## 1. Three-generator coordinates

Choose integers
\[
 a,d\ge2,\quad 0\le c\le a/2,\quad 0\le b<d,\quad r,s\ge0,\quad
 r+b,\ s+c,\ r+s\ge2 .
\]
Put
\[
 x=ad-bc,\qquad y=dr+bs,\qquad z=cr+as.
\]
Require \(\gcd(x,y,z)=1\) and \(x,y,z>0\). Define the set of pairs
\[
 R=\{(i,j):0\le i<a,\ 0\le j<d,\ i<a-c\ \text{or}\ j<d-b\}
\]
and the matrix
\[
 D=\begin{pmatrix}a&-c\\-b&d\end{pmatrix}.
\]
All coordinates hereafter are integers. The weight of a canonical triple \(v=(e,i,j)\), \(e\ge0,\ (i,j)\in R\), is \(B(v)=ex+iy+jz\).

Every element of \(B=\langle x,y,z\rangle\) has exactly one canonical triple. Indeed the three substitutions
\[
 Y^a\longrightarrow X^r Z^b,\qquad
 Z^d\longrightarrow X^s Y^c,\qquad
 Y^{a-c}Z^{d-b}\longrightarrow X^{r+s}                     \tag{1}
\]
preserve weight. They decrease in a monomial order comparing weight first, then preferring smaller \(X\)-exponent as the larger monomial, then larger \(Y\)-exponent if \(r=0\), larger \(Z\)-exponent if \(s=0\), with either choice otherwise. The positive weights make this a well order. Terminal monomials are exactly the canonical ones. All \(x\) residues are represented by \(iy+jz\) for nonnegative \(i,j\), since the residues generate the finite cyclic group. After the substitutions every residue occurs in \(R\), and \(|R|=x\), proving uniqueness. Each substitution has both sides of ordinary degree at least two. Thus the three distinct generators are minimal.

### Every minimal triple occurs up to a permutation

Suppose \(x,y,z\) are the three minimal generators of a numerical semigroup, provisionally unordered. For each generator \(u\) take the least positive multiple \(\alpha_u u\) expressible using the other two. If one such critical relation is pure on both sides, call it \(\alpha_y y=Kx\). Write \(x=gx_0,\ y=gy_0\) with coprime \(x_0,y_0\), so \(\alpha_y=x_0,\ K=y_0\). Write \(z=s x_0+c y_0\) with \(0\le c<x_0\). If \(s<0\), then \(0<c<x_0\) and \(cy=gz+(-s)x\), impossible by minimality of \(\alpha_y\). Thus \(s\ge0\), and \(g\ge2\) by minimality of \(z\). Take \(a=x_0,d=g,r=y_0,b=0\); these give the formulas above, except possibly \(c\le a/2\). In this case first interchange \(y,z\) if necessary, transposing the roles of the axes. More precisely replace \((a,d,b,c,r,s)\) by \((d,a,c,b,s,r)\), so the new \(c\) is zero.

In the remaining case write
\[
 \alpha_u u=b_{uv}v+b_{uw}w
\]
with positive coefficients for all three choices of \(u\). It follows that \(b_{uv}<\alpha_v\), since otherwise substitution of the relation for \(v\) and cancellation of the positive \(u\)-term gives a smaller positive multiple of \(u\). Adding the relations for \(v,w\) and moving the \(v,w\)-terms to the left gives \(b_{vu}+b_{wu}\ge\alpha_u\). Summing all three original equalities forces equality in each inequality because all weights are positive. Choose the names so \(b_{zy}\le\alpha_y/2\), and put
\[
 a=\alpha_y,\quad d=\alpha_z,\quad b=b_{yz},\quad c=b_{zy},
 \quad r=b_{yx},\quad s=b_{zx}.
\]
The three substitutions (1) hold with these weights and \(r+s=\alpha_x\). The following calculation verifies \(|R|=x\) without presuming the formulas. Surjectivity onto the residue classes holds by reduction. Two incomparable points of \(R\) cannot represent one residue, for then \(iy-jz\) would be a multiple of \(x\) with \(0<i<a,\ 0<j<d\), contradicting one of the critical exponents. For two distinct comparable points take their nonnegative difference \((i,j)\in R\). Then \(iy+jz=kx,\ k\ge r+s\). The relations
\[
 (b+j)z=(a-i)y+(k-r)x,\qquad
 (c+i)y=(d-j)z+(k-s)x
\]
force \(j\ge d-b,\ i\ge a-c\), a contradiction. Thus \(x=ad-bc\), and the expressions for \(y,z\) follow by solving the two relations. The degree inequalities on (1) follow from minimality. This proves the claimed coverage.

## 2. Rectangular divisor sets

Given a canonical triple \(w=(E,I,J)\), let \(\mathcal E_w\) consist of all canonical triples \(v\) with \(B(w)-B(v)\in B\). The following construction uses only fixed-size lists.

For \(0\le k\le3,\ 0\le l\le5\) set
\[
 H=E-rk-sl,\qquad (S,T)=(I,J)+D(k,l)^{\mathsf T}.
\]
For \(H\ge0\) include
\[
 [0,H]\ \times\ \bigl(R\cap((S,T)-R)\bigr).                  \tag{2}
\]
Every bracket denotes an inclusive integer interval. Decompose \(R\) as
\([0,a-c-1]\times[0,d-1]\) union \([0,a-1]\times[0,d-b-1]\).
The intersection in (2) is consequently a union of at most four rectangles computed by min and max. Discard empty pieces, replace lower endpoints of each surviving box by zero, and retain only the maximal top corners under coordinatewise order.

Here is the proof. If two canonical triples have weights adding to \(B(w)\), reduce their product by (1). The changes of the \((i,j)\) coordinates subtract the columns of \(D\), singly or together. The nonnegative totals \(k,l\) give exactly (2), and conversely (2) supplies a canonical complementary triple of coordinates \((H-e,S-i,T-j)\). Replacing lower endpoints by zero is valid because divisors of divisors are divisors and the canonical triples form a downward closed set.

To bound the totals let \(\mu=b/d,\ \nu=c/a\). For any \((i,j)\in R\),
\[
 \frac{i}{a}+\nu\frac{j}{d}<1+\nu-\mu\nu,\qquad
 \mu\frac{i}{a}+\frac{j}{d}<1+\mu-\mu\nu .
\]
These follow by using the two rectangles separately. Apply \(D^{-1}\) to the sum of the two pairs minus \((I,J)\). Its entries are nonnegative, giving
\[
  k<2+\frac{2\nu}{1-\mu\nu}\le4,\qquad
  l<2+\frac{2\mu}{1-\mu\nu}\le6.
\]
This proves the finite ranges.

In fact there are at most **eleven** maximal triples in \(\mathcal E_w\). For any such triple \(v\), the canonical complementary triple must have first coordinate zero since otherwise \(v\) can be increased in that coordinate. If the remaining pair of the complement is zero, \(v=w\). If both entries are positive, the pair of \(v\) must be a maximal corner of \(R\), since either available unit increase could be subtracted from the complement. This gives at most two choices, as only the highest first coordinate can be maximal at a fixed pair. For a complement with positive \(Y\)-coordinate alone, \(v\) is at the right edge of its row and its row index is \(J-bk+dl\in[0,d)\). For each \(k\) this determines \(l\) uniquely, and \(k=0\) forces \(l=0\), giving a divisor strictly below \(w\). There are at most three choices. For positive \(Z\)-coordinate alone the corresponding argument uses \(I+ak-cl\in[0,a)\) and gives at most five choices. The bound is \(1+2+3+5=11\).
## 3. Integer templates

In addition to the six parameters of Section 1 take an integer \(\delta\ge1\), \(t\in\{1,2,3\}\), and \(t\) canonical triples \(w_1,\dots,w_t\). Require \(w_i\notin\mathcal E_{w_j}\) for \(i\ne j\). Compute
\[
  \mathcal E=\bigcup_{j=1}^t\mathcal E_{w_j},\qquad m=|\mathcal E|,
  \qquad G=(m,\delta x,\delta y,\delta z).
\]
There are at most \(11t\le33\) boxes. Cardinality is a piecewise cubic expression in box endpoints, obtained for example by sorting the upper endpoints plus one on each axis, inserting zero, then summing products of consecutive interval lengths for the covered cells.

The remaining parameter conditions are as follows.

1. Require \(4\le m<\delta\min(x,y,z)\), \(\gcd(m,\delta)=1\), and all three unit triples in \(\mathcal E\).
2. Among all minimal triples of \(\mathbb N_0^3\setminus\mathcal E\) for the coordinatewise order retain just the canonical ones, in a list \(L\). For each \(v\in L\) choose a triple \(v'\in\mathcal E\) and an integer \(q_v\ge1\) satisfying
   \[
                   \delta B(v)=q_v m+\delta B(v').               \tag{3}
   \]
3. For each of the four entries \(g\) of \(G\) choose an index \(u\in\{1,\ldots,t\}\). For every \(j\) choose \(v_{gj}\in\mathcal E,\ q_{gj}\ge0\) satisfying
   \[
        g+\delta B(w_u)-\delta B(w_j)=q_{gj}m+\delta B(v_{gj}). \tag{4}
   \]

The output is \(\langle G\rangle\). All tests above are finite integer formulas of bounded size. For the boundary in test 2, the candidate coordinates are zero or an upper box endpoint plus one on the corresponding axis. Test absence and membership of every nonnegative immediate predecessor. The candidate claim follows because if such a predecessor belongs to a box and the point itself does not, that box ends just before this coordinate.

There are at most \(1+2N\) minimal excluded triples for a union of \(N\) origin boxes. To see the sharper bound, sweep the first coordinate downward from above all boxes. Its two-dimensional section starts empty, with the single minimal excluded pair \((0,0)\), and gains one origin rectangle at a time, breaking ties arbitrarily. Adding a rectangle \([0,U]\times[0,V]\) creates at most two new minimal excluded pairs. Such a pair has a predecessor in the new rectangle and is therefore on the line of first coordinate \(U+1\) or second coordinate \(V+1\). On each line an antichain contains at most one pair. A minimal excluded triple at layer \(e\) uses a minimal excluded pair of that layer which becomes covered in layer \(e-1\), or survives at layer zero if \(e=0\). Thus every triple is charged to a different created pair, including the initial pair. In particular \(|L|\le67\).

### Sufficiency

Use variables \(Q,X,Y,Z\) with weights \(G\). For a triple \(v=(e,i,j)\) write \(M_v=X^eY^i Z^j\). Add to the reductions (1) the rules
\[
                     M_v\longrightarrow Q^{q_v}M_{v'}\quad(v\in L). \tag{5}
\]
They decrease under the order comparing weight first, then preferring smaller \(Q\)-exponent as larger, then as in (1). The terminal monomials are exactly \(Q^j M_v\), \(v\in\mathcal E\): (1) forces canonicity, and a canonical triple outside \(\mathcal E\) contains a minimal excluded triple which must also be canonical.

All \(m\) residues are attained since the four weights have gcd one. Reducing the corresponding monomials proves that the \(m\) weights of the triples in \(\mathcal E\) hit every residue and hence are pairwise distinct modulo \(m\). Consequently all terminal monomials have distinct weights. No smaller weight in the same residue is in the semigroup. This proves
\[
             \operatorname{Ap}(H,m)=\{\delta B(v): v\in\mathcal E\}.
\]
It also proves that the binomials (1), (5), interpreted as left side minus right side, form a Gröbner basis of the entire defining ideal. There cannot be a nonzero reduced polynomial in the kernel because the images of its monomials are linearly independent. The four generators are minimal by the unit-triple condition, the Apéry property and minimality within \(B\).

A difference between two of the Apéry entries that belongs to \(H\) cannot use the generator \(m\), since that would contradict minimality of the larger entry in its residue class. Thus the semigroup order there is precisely divisibility inside \(B\). The maximal entries are exactly \(\delta B(w_j)\) by the construction and the incomparability test. Subtracting \(m\) gives the full pseudo-Frobenius set. Indeed a gap that becomes a member on adding any generator must go under addition of \(m\) to a maximal Apéry entry, and the same argument reverses. Test (4) is therefore the nearly Gorenstein criterion, with all membership witnesses explicitly parametrized.

### Necessity

Start from an arbitrary four-generated nearly Gorenstein semigroup of multiplicity \(m\). Take the gcd \(\delta\) of its remaining three generators and divide them by \(\delta\). They are a minimal triple. Section 1 supplies the parameters in some order. Every Apéry entry uses only these three original generators, and hence is \(\delta B(v)\) for a unique canonical triple. The entry set is downward closed in the semigroup order. By the type bound choose its at most three maximal entries as the \(\delta B(w_j)\). Their divisor sets in the three-generator semigroup give exactly \(\mathcal E\), so the cardinality formula recovers \(m\) and the first test holds. Any excluded triple has a strictly smaller Apéry representative in its residue, giving the parameters in (3). The nearly Gorenstein criterion supplies (4) after reducing its witnesses to Apéry representatives plus nonnegative multiples of \(m\). This proves exhaustion.

## 4. Minimal resolution, including graded matrices

The following recurrence specifies the maps from the parameters, with no search for an ideal or a syzygy generating set. Let \(P=K[Q,X,Y,Z]\) with weights \(G\). Use one degree-zero label in \(F_0=P\), augmented by the semigroup homomorphism. The columns \(G_1\) of \(d_1:F_1\to F_0\) are the at most 70 binomials in (1), (5), in that order and lexicographically within \(L\). Give every source label the weight of its column, including the degree of the target basis label.

For \(j=1,2,3\), given the ordered monic columns \(G_j=(g_a)\), form the following columns for \(d_{j+1}\) in lexicographic order of pairs. On the source basis of \(d_j\) compare terms \(U e_a\) by \(U\operatorname{lt}(g_a)\), breaking ties by larger index \(a\) first. Use every pair \(a>b\) whose leading terms use the same target basis label. Writing \(M_a,M_b\) for the monomial factors in those terms and \(D_{ab}=\operatorname{lcm}(M_a,M_b)\), put
\[
 U=D_{ab}/M_a,\qquad V=D_{ab}/M_b,\qquad
 g_{ab}=Ue_a-Ve_b-\sum_c h_c e_c .                            \tag{6}
\]
Here \(h_c\) are the division coefficients of \(Ug_a-Vg_b\) by the ordered list \(G_j\). Explicitly start \(h_c=0\). At each nonzero current leading term \(\lambda M e_\ell\) take the first column with leading label \(e_\ell\) and monomial \(M_c\mid M\). Add \(\lambda M/M_c\) to \(h_c\) and subtract that multiple of \(g_c\) from the current vector. All steps are homogeneous and strictly decrease the leading term. This is a finite sum formula, with a bound on steps given by the number of terms in that weighted degree of \(F_{j-1}\), at most \(\operatorname{rank}(F_{j-1})(1+\deg g_{ab})^4\). The matrix sizes before cancellation depend only on the initial bound 70, by taking at most a binomial coefficient of order two at each of three stages.

For exactness, \(G_1\) is a Gröbner basis by Section 3. Inductively, if \(G_j\) is a Gröbner basis of its image, division in (6) ends at zero. The resulting columns are syzygies with leading term \(Ue_a\), since the paired leading terms cancel before division. In any nonzero syzygy the largest image leading term must cancel between at least two labels. Taking the largest such label \(a\) and another \(b<a\) shows that the leading term of the syzygy is divisible by the leading term in (6). Thus the new list is a Gröbner basis of the kernel. This establishes exactness through \(F_3\) and gives the internal shifts by the column degree rule.

Finally, while any matrix has a nonzero scalar entry, take the first one in order of differential, row and column. For a pivot \(D_{ab}\) in that matrix \(D\) delete row \(a\), column \(b\), and use
\[
                  D'_{ij}=D_{ij}-D_{ib}D_{ab}^{-1}D_{aj}
\]
on the remaining entries. In the previous matrix delete column \(a\), and in the next delete row \(b\). Keep all surviving internal shifts. The operation splits off a homogeneous isomorphism between two free summands: use the pivot image as a target basis vector and clear its row from the other source columns. The adjacent deletion rules follow from vanishing of the composites.

Discard \(F_4\) after cancellation. To justify this even though the lists were stopped at that point, first extend to a free resolution by resolving the kernel of \(d_4\), and apply the same cancellations. Now \(d_4\) vanishes modulo the homogeneous maximal ideal. But \(\operatorname{Tor}_4^P(K[H],K)=0\), since the top Koszul homology consists of elements annihilated by all four variables, and already \(Q\) acts injectively. Thus the next map onto \(F_4\) is surjective modulo the maximal ideal, hence surjective by graded Nakayama. Therefore \(d_4=0\) after cancellation. The remaining three maps are exact and minimal because every remaining entry is in the homogeneous maximal ideal. They describe the entire graded resolution over the chosen field.

The final ranks are \(1,\rho,\rho+t-1,t\) with \(\rho\) the surviving number of columns of \(d_1\). For the last rank one can also reduce the Koszul complex first by the regular element \(Q\), after which its top homology is exactly the socle of the Artinian reduction, with the \(t\) indicated maximal Apéry entries as basis. The middle rank follows by taking ranks over the fraction field of \(P\).
## Checks and limitations

Run `python3 -I check.py`, followed by `python3 -I resolution.py` in this directory. The [first check](check.py) compares the boxes and boundary arithmetic with independently computed shortest-path Apéry sets on every minimally four-generated example of type at most three with largest generator at most 31. The [result](check.log) comprises 6,747 triples of parameter weights with the multiplicity appended, including 1,696 nearly Gorenstein cases. The [second check](resolution.py) implements the differential formulas over the rationals. It checks all composites, shifts, cancellations and the full Hilbert numerator against the Apéry set on seven examples, including representatives from the earlier families and a complete intersection. See [resolution.log](resolution.log). Add `--maps` to print all entries.

A multiplicity-indexed list of Kunz inequalities alone would have required growing numbers of variables. The bounded carry calculation is what removes that dependence. The construction permits repeated parametrizations and uses finite polynomial tests on integer parameters. No claim is made that the five previously listed patterns alone suffice. As a further test, one may extract sharper branch-specific bounds for the number of corners than the uniform value 33.

## References and supporting material

Dumitru I. Stamate, *Betti numbers for numerical semigroup rings* (2018), [arXiv:1801.00153](https://arxiv.org/abs/1801.00153).

[Problem statement](../problem.md) · [Earlier material](../answer.md)

[check.log](check.log) · [check.py](check.py) · [resolution.log](resolution.log) · [resolution.py](resolution.py)
