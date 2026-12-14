# Simultaneous grouping on four and three colors for the two long phases

Extension of duophase.md §4 and duobudget.md. The additional three-palette data here require the **full polynomial with t retained**. Hypotheses: as in returns.md with either endpoint types, before choosing directions, and with the exact neutral inventory obtained in duobudget.md. All lengths retained exceed the needed \(\exp(Cr^2)\) threshold.

## 1. Two-label extraction

Choose the common directions in duophase.md §4 subject to additional constraints from the triple sum
\[
                    (1+q^n)F_{012}+F_{013}+F_{023}
\]
where n is total order and \(F_J\) is the proper coloring scalar on the indicated colors. This sum is determined as the coefficient of \(t^3\) plus twice that of \(t^2\). Then **for each of the three palettes separately** the grouped identity holds for any fixed vector mass list using at most two modes. The directions are identical to those for four colors, whose grouped comparison remains valid without any restriction on modes.

To prove this, use all six cubics on palettes \(0bc\), for phases \(h=0,1\):
\[
        t^3-e_2(g)t-2e_3(g),\qquad g_i=x_i(\textstyle\sum x_j-x_i)^h,\quad x_i=q^i .
\]
The joint Galois group over \(\mathbb Q(q)\) is the direct product of six \(S_3\)'s. Here are reproducible checks of the short algebra (duotriple.py). Each specialization at \(q=2\) is irreducible over the rationals, so each monic cubic is irreducible before specialization by integrality. In order \(012,013,023\), h=0 then 1 in each, take out all factors \(q,q-1,q+1\) of each discriminant. The removed multiplicities and the remaining degree are
\[
 (3,2,0;4),\ (6,2,4;6),\ (3,2,0;7),\
 (6,2,3;13),\ (6,2,0;7),\ (12,2,3;13).
\]
The product of the remaining factors modulo 5 has degree 50 with gcd of degree zero with its derivative. Thus each cubic has a simple discriminant zero private to that cubic, giving a transposition fixing the other five (at a triple root the discriminant would have order at least two). Conjugating by the transitive action on that cubic proves the product assertion. At zero the orders of roots are \(b/2,b/2,c\) for h=0, and \(b,b,c\) for h=1 by direct substitution.

Expand all three-palettes in projectors as in duophase.md, keeping the two contributions 012 and \(q^n\) times 012 separate. Include q as a monomial factor, so n is a linear expression in the actual lengths with a constant term \(O(r)\). After clearing denominators, all coefficients have degree \(O(r)\) and there are at most \(8\cdot3^r\) terms. The Wronskian argument of duophase §4 on this fixed-degree joint field, now with the derivation also multiplied by q, bounds the order of a monomial ratio by \(\exp(O(r))\) under **every** conjugation whenever two nonzero terms lie in the same minimal dependence. Change the root permutation of just one cubic; subtracting two such bounds shows that for the exponent difference vector of that cubic, the difference of any two entries has magnitude at most \(\exp(O(r))\). This holds even for terms on distinct palettes, with unused exponents zero.

Add precisely these bounded entry-difference equations (with actual right sides) to the linear system of duophase §4. They preserve the \(\exp(O(r^2))\) vertex estimate and so permit simultaneous positive integral directions. For two terms within a minimal dependence on the **same** palette, their grouped masses now coincide: the three differences in each phase agree, and their sum is zero by the phase totals. If instead a term belongs to a dependence involving another palette, its masses in each phase must be equal for all three labels. A term omitting any one label cannot have this property, since there is at least one run and all directions are strictly positive. Thus for any fixed list using at most two labels the surviving terms cancel separately for that palette and list. Divide by \(1+q^n\) for 012 to conclude. Zero terms require no argument.

## 2. Three-palette coefficients

Use p=2 below, retaining p=3 for comparison; the number of colors is \(p+1\). Center their indices by the mean, calling them \(\gamma\); take \(q=e^z\), \(x=\exp(\gamma z)\), and normalize the motif letters by dividing the leaf factor by p. Use the same notation as returns.md, with T the common direction total. Let \(\Pi,\Theta\) have constant terms \(-1/p\) at H ends and \(-(p-1)\) at V ends. At positive u use the coefficients from left and right respectively,
\[
 \Pi_u=\omega_u^+(-p)^{Z_u^+},\qquad
 \Theta_u=\omega_u^-(-p)^{Z_u^-},\qquad
 \omega_u=s_u\ \text{at turns},\quad
 \omega_u=(p^2-1)(c-h)/p\ \text{at returns}.
\]
Use zero off cuts, and include one true site of a return in Z. Then
\(\Pi\Theta=\Pi'\Theta'\) modulo \(t^T\) in the formal mass variable t, for **both** p.

For the negative-mode switch expansion use \(a_h=1-h/p\), \(b_h=1/2-3h/(2p)+h(h-1)/(2p^2)\) on phase h. Set
\[
 r_h=(p+1)b_h/a_h-p a_h,\quad
 h_{ij}=(r_0-r_1)\sqrt{C_i C_j}/(\alpha_i-\alpha_j)
\]
for the two distinct negative labels. At p=2, \(r_0-r_1=2\), rather than 1. The quantities \(\alpha_i,C_i\) retain the secular definitions of duoinverse. In particular the root \(\alpha_i\) for a given label is the same on the two long phases. The normal form of returnasym.md §1 gives
\[
  F_{ij}(u)=s_u+
       \big(d_{ij}(s_u X_u+\rho_u)+s_u t_{s_u,ij}\big)z+O(z^2),
\]
where X counts true sites with weights \(a_h\) as before, and the **normalized** values of \(\rho\) for p=2 are
\[
                   -5/4,\qquad7/4,\qquad-5/2
\]
for 11,00,22 respectively.

For verification, the negative eigenvectors use \(\mathrm i\sqrt{C_i}(w_i+O(z))\) with first correction modulo multiples of \(w_i\) equal to
\(-b_h({\bf1}+2\alpha_i w_i)/a_h+r_h C_i w_i^2\).
This follows by the same expansion as duoinverse §1, since \(g_{h,c}=1+a_h\gamma_c z+(b_h\gamma_c^2+\text{constant})z^2+\cdots\). The positive eigenvector starts as \(\sqrt{p/(p+1)}({\bf1}-a_h\gamma z/(p+1))\). Thus H has leading distinct-negative entry \(h_{ij}z\), and \(H_{+,i}\sim\mathrm i\sqrt{C_i/(p(p+1))}z\). The endpoint ratios divided by this latter leading term are \(-1/p\) and \(-(p-1)\), by the same projection identities as in duoends §2.

In the return calculation of returns.md §1 replace \(u,v\) there by \(U=-(c-h)/p,\ V=(c-h)(c-h-p-1)/(2p^2)\). The negative-to-positive and reverse entries in the relative leaf multiplier start at \(-\mathrm i\sqrt{p(p+1)C_i}U z,\ \mathrm i\sqrt{(p+1)C_j/p}U z\); the distinct-negative entries divided by \(\sqrt{C_iC_j}z^2\) start at \((p+1)V+U(a_h-(p+1)b_h/a_h)\). It follows that \(\rho\) is
\[
 \frac{2(p+1)V+2U(a_h-(p+1)b_h/a_h)-p(p+1)U^2}{r_0-r_1}.
\]
The leading mixed entry of J relative to \(H_{+,i}\) is \(-(p^2-1)(c-h)\). Dividing by \(p^2\) for the all-positive join and extracting one midpoint factor \(-1/p\) proves the return weight in the physical convolution, which now follows exactly as in returns.md §3 by the two-label grouping. No separated three-label identity at p=2 is asserted.
