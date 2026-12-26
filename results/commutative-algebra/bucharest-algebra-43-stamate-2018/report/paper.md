# Unbounded type and simultaneous Betti growth with eight generators

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/commutative-algebra/bucharest-algebra-43-stamate-2018/report) · Proposed counterexample

## Abstract

A family of numerical semigroup rings of embedding dimension eight has unbounded type and simultaneously unbounded positive Betti numbers in the resolution over its polynomial ring. The construction deletes selected elements from a symmetric semigroup. Homology of the resulting degree complexes gives lower bounds independent of the field. The examples lie in the almost Gorenstein class and hence also in the nearly Gorenstein class.

## Introduction

### The problem

Fixing the number of generators of a numerical semigroup ring might appear to bound the complexity of its relations. A family with eight generators makes the type and all positive Betti numbers grow together. The same examples apply to both classes in the question.

### Method

Each selected deletion creates a potential contribution to type. For the higher Betti numbers the same deletions have to leave detectable cycles in several dimensions. The degree complexes separate these contributions so that they can be counted over every field.

## Problem and results

[Stamate, Question 3.7](https://arxiv.org/abs/1801.00153) asks whether the type and the remaining Betti numbers of an almost or nearly Gorenstein numerical semigroup ring admit bounds in terms of the embedding dimension. Both classes have a **negative** answer. The almost Gorenstein class is contained in the nearly Gorenstein class. Even excluding the symmetric examples from the former, all positive Betti numbers can diverge together over every field.

Take any even integer \(h\ge4\), and set
\[
 m=h+1,\quad n=h-1,\quad L=h-1,\quad p=h^2+1,\quad b=3h^2+1,
\]
\[
 f=2h^3-3h^2-1,\qquad A=3hb-2f=5h^3+6h^2+3h+2.
\]
Use the eight generators
\[
 g_{ijc}=A+ihm+jhn+cp,\qquad i,j,c\in\{0,1\}.
\]
Write \(H=\langle g_{ijc}\rangle\). The offsets are distinct, since \(hm,hn,p\) are distinct and the largest of the three is strictly less than the sum of the smaller two. The offsets lie between zero and \(b\), with \(b<A\), so no generator is redundant. Since \(\gcd(m,n)=\gcd(h,p)=1\), the gcd is one. In particular \(H\) is numerical of embedding dimension eight.

The argument will prove that \(H\) is almost symmetric and has
\[
  F(H)=(3h+1)A+f,\qquad t(H)=2h+1 .
\]
Further, for \(h\ge18\), the total Betti numbers over the polynomial ring in the eight generators satisfy
\[
 \beta_i(K[H])\ge h-15 \qquad(1\le i\le7).
\]
Here \(\beta_0=1\) as usual. The proof uses two elementary decompositions of sums, then a direct computation in the Koszul complex.

## 1. One missing split

A numerical semigroup \(S\) is symmetric if exactly one of \(x,F(S)-x\) belongs to \(S\) for each integer \(x\). Let \(C=\langle m,n\rangle\). It is symmetric with Frobenius number
\[
 F_0=mn-m-n=h^2-2h-1.
\]
In fact write any integer uniquely as \(am+dn\) with \(0\le d<m\). Membership is equivalent to \(a\ge0\), and the complement in \(F_0=-m+(m-1)n\) has first coefficient \(-1-a\).

Write \(T=m+n=2h\). For any integer \(k\ge0\) the set
\[
 \{x\in C:kT-x\in C\}
\]
is the grid \(G_k=\{am+dn:0\le a,d\le k\}\) with one exception. At \(k=L\) there is one more point \(x_*=hn=(m-1)n\).

Indeed the factorization of \(kT\) obtained by adding factorizations of the two parts has counts \((k+rn,k-rm)\) for some integer \(r\). For \(r=0\) both counts in the first part already fit. For \(r>0\), \(k\ge m\). If its first count exceeds \(k\), replace \(n\) copies of \(m\) by \(m\) copies of \(n\), repeating at most \(r\) times. There are enough copies for every replacement, and the second count stays at most \(k\). The case \(r<0\) works in the other direction whenever \(k\ge m-1\). If \(k<m-1\), a negative \(r\) requires \(k\ge n=m-2\), hence \(k=L=n\) and \(r=-1\). The total counts then equal \((0,2h)\). Among counts \(d=0,\ldots,2h\) of \(n\), those at most \(L\) fit, and those at least \(m\) fit after a single replacement. The remaining \(d=h\) has no alternative representation and gives \(x_*\). Both parts are then equal to \(x_*\).

## 2. Exactly \(h\) missing atoms

Put \(B=hC+\mathbb N_0 p\). Since \(p>F_0\), one has \(p\in C\). Write an integer uniquely as \(u=h x+z p\), where \(0\le z<h\). Then \(u\in B\) exactly when \(x\in C\). This follows by reducing the coefficient of \(p\) modulo \(h\) and absorbing carries into \(C\). In particular \(B\) is symmetric with Frobenius number \(f=hF_0+(h-1)p\), by complementing \(x\) in \(F_0\) and \(z\) in \(h-1\).

Let \(W=\{ihm+jhn+cp:i,j,c\in\{0,1\}\}\) be the offset set, with \(\max W=b=hT+p\). The \(k\)-fold sum of \(W\) is
\[
 kW=\{h x+z p:x\in G_k,\ 0\le z\le k\},
\]
since all three counts can be chosen independently. Define a larger set of allowable offsets by
\[
   D_k=\{u\in B:kb-u\in B\}.
\]
The claim is
\[
 D_k=kW\quad(k\ne L),\qquad
 D_L\setminus LW=\{h x_*+z p:0\le z<h\}.                  \tag{1}
\]
Certainly \(kW\subseteq D_k\). For the converse take \(u=h x+z p\in D_k\) in the reduced form. If \(z>k\), then \(k<L\) and \(kT-x-p\in C\) from \(kb-u\in B\). This forces \(kT-p\in C\), whereas
\[
 kT-p=F_0-(L-k)T\notin C.
\]
Here \(p=LT-F_0\). Thus \(z\le k\). Set \(q=\lfloor(k-z)/h\rfloor\). It is known \(x,kT-x+q p\in C\). For \(k\le L\) one has \(q=0\), so the assertion follows from Section 1 and uniqueness of reduced form.

For \(k\ge h\), choose the largest \(j\le q\), \(j\ge0\), with \(x-jp\in C\). If \(j=q\) one has \(kT-(x-jp)\in C\). Otherwise \(x-(j+1)p\notin C\), so symmetry gives \(F_0-(x-(j+1)p)\in C\). Add \((k-L)T\) to obtain the same assertion \(kT-(x-jp)\in C\). Therefore \(x-jp\in G_k\), and the argument uses the offset representation with \(z+jh\le k\) in place of \(z\). This proves (1).

## 3. Lifting the split sets to numerical semigroups

Define \(H'=\{kA+u:k\ge0,\ u\in D_k\}\). It is closed under addition, contains \(H\), and hence is numerical. By (1),
\[
 H'\setminus H=U,\qquad
 U=\{u_z=LA+h x_*+z p:0\le z<h\}.                         \tag{2}
\]
To see that no listed difference disappears on projection, all elements of length \(k\) lie in \([kA,k(A+b)]\). The length-\(L\) interval meets no other such interval since \(L b<A\). Also every \(u_z\) is an atom of \(H'\). Otherwise its positive summands would have lengths adding to \(L\), each smaller than \(L\), and (1) would put both summands in \(H\).

The next steps verify symmetry of \(H'\). For any integer \(y\) take the least \(u\in B\) in the class of \(y\bmod A\), and write \(y=kA+u\) with \(k\in\mathbb Z\), \(v=kb-u\). Then
\[
 y\in H' \iff v\in B .
\]
In one direction \(v\in B\) forces \(k\ge0\), as both \(u,v\) are nonnegative. In the other, any representation with a larger \(u'=u+iA\) uses \(v'=v-i(A+b)\in B\). Since \(A+b>f\), adding back \(i(A+b)\) gives \(v\in B\).

It follows that \(A\in B\) and \(u-A\notin B\). By symmetry of \(B\), \(u'=f+A-u\) is in \(B\) and \(u'-A\) is not. Thus \(u'\) is also the least representative of its residue. For
\[
 F=(3h+1)A+f,\qquad F-y=(3h-k)A+u',
\]
the new \(v\)-coordinate is \(f-v\), since \(3hb=A+2f\). Exactly one of \(y,F-y\) belongs to \(H'\). Hence \(F\) is its Frobenius number.

The set \(U\) lies strictly below \(F/2\), using \(Lb<A\). Thus \(F\) is also the Frobenius number of \(H\). The only gaps of \(H\) whose complements are gaps are precisely \(U\cup(F-U)\). Each element of \(U\) is a pseudo-Frobenius number of \(H\), since adding a positive element of \(H\) gives a decomposable element of \(H'\), hence one in \(H\). For \(u\in U\) and \(s\in H\setminus\{0\}\), \(u-s\notin H'\) by atomicity and \(u\notin H\). Consequently \(F-u+s\in H'\), and this element exceeds \(F/2\), so belongs to \(H\). The gaps in \(F-U\) are therefore pseudo-Frobenius as well. A gap other than \(F\) with nongap complement cannot be pseudo-Frobenius, since adding the complement gives \(F\).

This proves almost symmetry and gives the exact pseudo-Frobenius set
\[
                \{F\}\ \sqcup\ U\ \sqcup\ (F-U).
\]
Its cardinality \(2h+1\) is the Cohen–Macaulay type. The equivalence of almost symmetry and almost Gorensteinness is the numerical criterion used in [Stamate, §3](https://arxiv.org/abs/1801.00153). For the nearly Gorenstein criterion, the same \(F\) works for every generator \(g\), since \(g+F-w\in H\) for each pseudo-Frobenius number \(w\). See [Moscariello–Strazzanti, Proposition 1.1](https://arxiv.org/abs/2501.08260).
## 4. Simultaneous growth of all positive Betti numbers

Fix \(h\ge18\). For any integer \(y\) take the simplicial complex on the eight generator labels with faces
\[
  \Delta_y=\{S:y-\textstyle\sum_{g\in S} g\in H\}.
\]
It records the subsets of generators that can be used, each at least once, in some factorization of \(y\). Over any field \(K\), the degree-\(y\) part of the Koszul complex of the polynomial variables with coefficients in \(K[H]\) is the augmented simplicial chain complex of \(\Delta_y\), shifted by one. Indeed each allowed label set has one coefficient monomial of the requisite degree, and multiplication by the omitted generator gives the coefficient monomial for the smaller set. It follows that \(\beta_{i,y}=\dim_K\widetilde H_{i-1}(\Delta_y;K)\).

For \(2\le d\le8\), fix any set \(J\) of \(d\) generators having both second coordinates \(j=0\) and \(j=1\). Write \(P,Q,R\) for the respective totals of \(i,j,c\) over \(J\). For each \(8\le z\le h-8\) take
\[
 y=u_z+\sum_{g\in J}g,\qquad k=L+d .
\]
This is in \(H\) by Section 3. Every factorization has length \(k\), since \(kb\le(h+7)b<A\) and \(kA\le y\le k(A+b)\). Its total third coordinate must be \(z+R\), since this count is determined modulo \(h\), lies in \([8,h-4]\), and \(k\le h+7\). The counts of the first and second coordinates must represent
\[
                  Pm+(h+Q)n.
\]
There are exactly two possibilities within the length bounds,
\[
                 (P,h+Q),\qquad (P+n,Q-1).
\]
Indeed all choices have the form \((P+rn,h+Q-rm)\). Since \(P\le4\), values \(r<0\) are impossible. Values \(r\ge2\) exceed the available length. Both listed possibilities fit since \(1\le Q\le d-1\).

Write \(I_a\) for the four vertices with \(i=a\), and \(J_a\) for those with \(j=a\), for \(a=0,1\). The two possibilities give \(\Delta_y=C_1\cup C_2\), with conditions on a face \(S\) as follows.
\[
\begin{array}{c|cc}
 C_1 & |S\cap I_1|\le P      & |S\cap J_0|\le d-Q-1\\
 C_2 & |S\cap I_0|\le d-P    & |S\cap J_1|\le Q-1
\end{array}
\]
To see sufficiency, any prescribed vertices can be extended if and only if in each coordinate both the number of zeros and the number of ones needed by those vertices are available. The remaining entries in each coordinate are filled independently. The unlisted capacities are all at least four, including \(k-(z+R)\ge5\), and cannot constrain a subset of the eight distinct vertices.

Both \(C_1,C_2\) are cones, respectively with a vertex in \(I_0\cap J_1\) and \(I_1\cap J_0\). Their intersection contains no face of size greater than \(d-2\), by the two \(J_a\) bounds. Yet it contains
\[
           \partial( J\cap J_0 ) * \partial( J\cap J_1 ),
\]
where \(\partial(V)\) is the boundary of the simplex on \(V\). In fact any subset of \(J\) satisfies the two first-coordinate bounds and omitting at least one vertex from each second-coordinate class gives the other bounds. This join is a \((d-3)\)-sphere, with the boundary on a singleton taken to be \(\{\varnothing\}\). Its fundamental cycle cannot bound in the intersection because there are no higher-dimensional faces. Reduced Mayer–Vietoris gives
\[
 \widetilde H_{d-2}(\Delta_y;K)
       \simeq\widetilde H_{d-3}(C_1\cap C_2;K)\ne0.
\]
For \(d=2\) the two cones have disjoint vertex sets and the same conclusion follows from disconnectedness. Since \(z\) gives \(h-15\) distinct values of \(y\), this proves the claimed lower bounds with \(i=d-1\).

## Checks, comparison and scope

The initial idea of lifting every split without adjusting \(p\) fails. Uncontrolled carries may introduce further missing offsets in arbitrary degrees. Choosing \(p=LT-F_0\) allows the symmetry argument in (1), which is the reason for this specific third step.

Run `python3 -I check.py` here. The [check](check.py) computes the Apéry set independently by shortest paths for every even \(4\le h\le36\), then compares the entire pseudo-Frobenius set and the genus against the formulas. See [check.log](check.log). For example \(h=4\) gives generators \(430,442,447,450,459,462,467,479\), Frobenius number \(5669\), and type nine.

The [recent negative answer to Bresinsky's problem, Theorems 1.1–1.2](https://hexagonmath.org/pdf/2611.01354v1) uses a related Boolean cube for simultaneous growth of the interior Betti numbers in the **symmetric** class. Its type is one. The present construction uses the cube idea with different steps and a different proof to produce unbounded type too. No verification of that preprint is needed for the argument above. This resolves the requested uniform boundedness question. Neither a claim of optimal embedding dimension nor a claim about the separate subclass of nearly Gorenstein rings that fail almost Gorensteinness is needed. A further test is to lower the embedding dimension by reconsidering the simultaneous independent count conditions in Section 4.
An additional independent test is `python3 -I complexes.py`. For $h=18$ it takes all 225 permitted choices of $J$ and each of the three allowed $z$. In each case it computes the faces directly from the Apéry set, compares them with the cone model and checks the homology dimension by binary matrix rank. All 675 cases passed. See [complexes.py](complexes.py) and [complexes.log](complexes.log).

## References and supporting material

Dumitru I. Stamate, *Betti numbers for numerical semigroup rings* (2018), [arXiv:1801.00153](https://arxiv.org/abs/1801.00153).

[Problem statement](../problem.md) · [Earlier material](../answer.md)

[check.log](check.log) · [check.py](check.py) · [complexes.log](complexes.log) · [complexes.py](complexes.py)
