# Primitive detection on two families of sextic fourfolds

**Result.** In the two families below, the entire primitive fixed space at the generic point has a basis of respectively one and two explicit classes. These classes are detected by explicit smooth projective threefolds. The same holds for a Hilbert set of rational parameters for each fixed coefficient prime. An explicit smooth specialization defeats every detector through the original fixed section. It does not defeat detection itself.

The universal fourfold case remains open. This is a mathematical argument with selected algebraic steps checked in Lean, with no claim of priority. The arithmetic pole comparison in §6 is conditional. Sections 1–5 do not use that comparison or a conjectural cycle-class theorem.

## 1. The two families

Let $k$ be a number field or a finite field of characteristic $p>5$. Fix $\ell$ invertible in $k$. Use geometric étale cohomology over an algebraic closure, with $\mathbf Q_\ell$ coefficients. Write $a,b,c,u,v,s$ for homogeneous coordinates on $\mathbf P^5$ and put

$$F=u(a^5-c^5)+v(b^5-c^5)+u^6+v^6,\qquad X_G=V(F+sG),$$

where $G$ is homogeneous of degree five. Put

$$D=V(s,F),\quad P=V(u,v,s),\quad Q=V(a+u,b+v,c).$$

Here $P,Q$ are disjoint planes. The threefold $D$ contains $P$ and meets $Q$ along the line $s=0$ on $Q$.

* Family 1 allows every quintic $G$.
* Family 2 uses the vector subspace of quintics vanishing on $Q$.

For each family let $B$ be the nonempty smooth-member open in the corresponding affine parameter space. Nonemptiness follows also from the construction below. Write $r=1,2$ for the family number and $P_1=P$, $P_2=Q$. Let $h$ denote the hyperplane class and $w_i=6[P_i]-h^2$. The planes in these formulas are those imposed by the family.

**Theorem.** For the generic member over $k(B)$,

$$H^4(X_{\overline{k(B)}},\mathbf Q_\ell(2))^{G_{k(B)}}=
\mathbf Q_\ell h^2\ \oplus\ \bigoplus_{i=1}^{r}\mathbf Q_\ell w_i.$$

The primitive fixed space is the second summand. In particular every nonzero primitive fixed class pulls back nontrivially along at least one of the maps $P_i\times\mathbf P^1\to P_i\hookrightarrow X$. The result holds for every $\ell$ as above. Over a number field, for a fixed $\ell$, it holds outside a thin set of $B(k)$ as well.

## 2. A small resolution and an upper bound on support

The partial derivatives of $F$ force $u=v=0$ at any singular point of $D$. Indeed, if only $u$ is nonzero among $u,v$, the derivatives in $a,c$ force $a=c=0$, contradicting the derivative in $u$. Exchanging the two pairs treats the other case. If both are nonzero then $a=b=0$ and $6u^5=6v^5=c^5\ne0$, while $u+v=0$, a contradiction. On the plane $P$ there are precisely 25 singular points with $c=1$ and $a^5=b^5=1$. At each, $u,v,A=a^5-c^5+u^5,B'=b^5-c^5+v^5$ form local étale coordinates and the equation is $uA+vB'=0$.

Resolve $D$ by the incidence threefold $Y\subset\mathbf P^4\times\mathbf P^1$ with coordinates $[\lambda:\mu]$ on the second factor and equations

$$u\mu=v\lambda,\qquad \lambda A+\mu B'=0.$$

Projection is an isomorphism where $(u,v)\ne0$ or $(A,B')\ne0$ and the exceptional fibres are lines. In the first affine chart at a node the equations solve for $v,A$ as $v=u\mu,\ A=-\mu B'$, and similarly on the other chart. Thus $Y$ is smooth. The first equation defines a smooth ample divisor of bidegree $(1,1)$, the second cuts a smooth ample divisor of bidegree $(5,1)$ on it. Twice applying weak Lefschetz gives $b_2(Y)=2$, and Poincaré duality gives $b_4(Y)=2$. Proper excision gives $H^4(D)\simeq H^4(Y)$ since both $H^3$ and $H^4$ of the exceptional union of lines vanish.

Set $Z_1=D$ and $Z_2=D\cup Q$. The intersection $D\cap Q$ is a line, so Mayer–Vietoris gives $b_4(Z_r)=1+r$. Duality for supports on a smooth fourfold gives

$$H^4_{Z_r}(X,\mathbf Q_\ell(2))\simeq H^4(Z_r,\mathbf Q_\ell(2))^\vee.$$

In particular the kernel of restriction to $X\setminus Z_r$ has dimension at most $1+r$. This holds on **every** smooth fibre.

## 3. The lower bound, intersection numbers, and actual detectors

The normal sequence of a plane on a smooth degree-$d$ hypersurface in $\mathbf P^5$ gives $c(N_{P_i/X})=(1+H)^3/(1+dH)$ on the plane. Thus its self-intersection is $d^2-3d+3$. For sextics the values are

$$h^4=6,\quad h^2[P_i]=1,\quad [P_i]^2=21,\quad [P_1][P_2]=0.$$

Weak Lefschetz and duality give $b_2(X)=b_6(X)=1$. Hence testing primitivity in degree four amounts to pairing with $h^2$. Each $w_i$ is primitive. Its integrals on the available planes form the matrix

$$M_{ij}=\int_{P_i} w_j=126\,\delta_{ij}-1.$$

For $r=1$ this gives 125. For $r=2$ the determinant is $125^2-1=15624$. Both are nonzero in every $\mathbf Q_\ell$. The classes $h^2,[P_1],\ldots,[P_r]$ are independent, and all are supported on $Z_r$ since $h^2$ can be represented by intersecting $D$ with a hyperplane. This attains the upper bound in §2. Their span $C_r$ is nondegenerate because $h^2$ is orthogonal to the primitive part and the primitive Gram matrix is $6M$.

Every nonzero member of the primitive part of $C_r$ has a nonzero integral on some $P_i$. The corresponding map from $P_i\times\mathbf P^1$ detects it, since the projection has a section. In family 1 the single map $Y\to D\hookrightarrow X$ also works, because restriction to $D$ followed by restriction to $P$ is nonzero and $H^4(D)\to H^4(Y)$ is injective.

## 4. Why these are all the generic fixed classes

Let $\pi:\mathcal X_B\to B$ be the universal smooth family. The space $W$ of geometric monodromy invariants in $R^4\pi_*\mathbf Q_\ell(2)$ contains $C_r$, via the constant algebraic cycles. We show $W\subset C_r$. Consider the full incidence variety $\mathcal X$ before discarding singular parameters. On $s=1$, outside the imposed planes, its projection to the point coordinates is an affine bundle over

$$U_1=\mathbf A^5,\qquad U_2=\mathbf A^5\setminus\mathbf A^2.$$

Indeed the single equation is a surjective linear evaluation in the coefficients of $G$ with specified right-hand side. In family 2 at least one of $a+u,b+v,c$ is nonzero and it can be multiplied by $s^4$. Call this affine bundle $E$. Homotopy invariance and purity for the codimension-three linear subspace give $H^4(E)=0$.

**Characteristic zero.** Embed the base number field into $\mathbb C$. Take a projective compactification of the incidence variety and resolve it without modifying the smooth open $\mathcal X_B\cup E$. Both opens are irreducible and meet. One may take the closure of their union. By the [global invariant cycle theorem, Theorem 5.2.9](https://webusers.imj-prg.fr/~fouad.elzein/Hodge.pdf#page=275), every geometric invariant extends to that compactification. By comparison the statement applies with $\mathbf Q_\ell$ coefficients. Restriction to $E$ vanishes, hence so does restriction to the complement of $Z_r$ in each smooth fibre. Section 3 now gives $W=C_r$.

**Finite base field.** In this paragraph omit the Tate twist. Smooth projective Leray degeneration by relative hard Lefschetz gives a surjection from $H^4(\mathcal X_{\bar B})$ onto $H^0(\bar B,R^4\pi_*\mathbf Q_\ell)=W$ in untwisted notation, where $\bar B=B_{\bar k}$. The target has weight 4 by evaluation at a closed point (one may first extend the finite field). Each invariant thus has a lift in the weight-4 generalized Frobenius eigenspaces, after extending coefficients if needed. Let $O=E\cap\mathcal X_B$ and $n=\dim E$. The compact-support group $H_c^{2n-4}(E)$ vanishes by duality. Localization gives a surjection $H_c^{2n-5}(E\setminus O)\to H_c^{2n-4}(O)$. The [compact-support weight bound](https://math.stanford.edu/~conrad/Weil2seminar/Notes/L24.pdf#page=1) and duality imply $H^4(O)$ has weights at least 5. The lift restricts to zero on $O$, and then on each fibre complement. Again $W=C_r$.

The arithmetic fixed space at the generic point is contained in $W$ because the absolute Galois group of the function field surjects onto the étale fundamental group of the normal parameter open. The generators of $C_r$ are defined over the ground field. This proves equality.

**Nonempty parameter open.** Away from $Z_r$, evaluation with first derivatives is surjective in the affine chart: in family 2 multiply a nonvanishing linear generator by a varying quartic. In family 1 unrestricted quintics suffice. Singularity imposes six independent conditions while the point varies in dimension five. Along the smooth locus of $D$ the fixed derivatives already suffice. At the 25 nodes it suffices to make $G$ nonzero, possible even in family 2 since $c=1$ there. Along $Q\setminus D$ three independent normal derivatives can be varied and the point varies in dimension two. These incidence dimension bounds show smoothness for general coefficients.

**Rational parameters.** Fix $\ell$. In a stable lattice take finitely many matrices in the arithmetic monodromy image spanning its $\mathbf Q_\ell$-linear span. A nonzero minor remains nonzero after any sufficiently close perturbation. Apply [Hilbert irreducibility for finite quotients, §3.3](https://www.math.mcgill.ca/~darmon/pub/Articles/Serre/c.pdf#page=38) to the representation modulo $\ell^n$ for sufficiently large $n$. Outside a thin set the specialized image surjects onto that finite quotient. Thus the specialized matrices have the same linear span as the original matrices. To see directly that fixed spaces agree, include the trivial representation as an extra summand before taking the span, so combinations preserve the sum of coefficients. This gives the claimed equality of fixed spaces for these specializations. No assertion about all rational points follows.

## 5. A smooth specialization where the original detector fails

Take the explicit member $G_*=cs^4+c^5$. Its equation is

$$u(a^5-c^5)+v(b^5-c^5)+u^6+v^6+cs^5+sc^5=0.$$

This member contains both planes. It is smooth over $\mathbf F_{31}$ and $\mathbf Q$. Here is an exact check over the algebraic closure of $\mathbf F_{31}$. If $c=0$, vanishing of the six derivatives successively forces $u=v=a=b=s=0$. Otherwise scale $c=1$. Vanishing of the $a,u$ and $b,v$ derivatives forces $u,v$ individually to be roots of $z(6z^5-1)$. These are exactly $0,3,6,12,17,24$ in characteristic 31. The other derivatives imply $5s^4+1=0$ and $25(u+v)=24s$. None of the 36 pairs satisfies $5(25(u+v))^4+24^4=0$. The proof in [Sextic.lean](Sextic.lean) works over every field of that characteristic. Properness of the projective singular locus over $\mathbf Z_{(31)}$ then rules out a singularity in characteristic zero.

On this member put $t=w_1+125w_2$. It is a primitive arithmetic invariant with

$$\int_P t=0,\qquad\int_Q t=15624\ne0.$$

In fact $t|_D=0$. It is orthogonal to $C_1$, which by §§2–3 is the full image of cohomology with supports in $D$. Under support duality, restriction is the transpose of that map. Thus **every** map factoring through $D$ misses $t$, whereas $Q\times\mathbf P^1$ detects it. The same calculation works on every smooth member of the second family. The generic result for family 2 does not determine the entire fixed space of this particular explicit member.

## 6. What the Langlands result would add

Fix a number-field member. Write $V_\ell=H^4(X_{\bar k},\mathbf Q_\ell(2))$ and use the incomplete $L$-function with Euler factors at the bad places and primes above the coefficient primes removed. The relevant comparison to check against [the anonymous Langlands challenge](https://github.com/constantterm/gln/blob/main/Challenge.lean#L37634-L37649) and the [separate arithmetic tensor curve scope](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/docs/389.md) is

$$\operatorname{pole}_{s=1} L^S(V_\ell,s)
= [V_\ell^{ss}:\mathbf1].$$

This is at $s=3$ in the untwisted convention. One needs the comparison with the actual geometric factors, identification of trivial constituents, and nonvanishing of the nontrivial factors at that point. A zero-location statement by itself is insufficient. Here this equality is a **hypothesis**, not a verified import.

Under that hypothesis the argument in §4 for **one** coefficient prime $\ell_0$ gives the result simultaneously for **all** coefficient primes on the same Hilbert set. Indeed geometric monodromy is semisimple on this smooth projective family's cohomology in characteristic zero (Deligne). Its fixed part is $C_r$. The orthogonal complement has no trivial geometric subquotient and hence no trivial arithmetic subquotient. The augmented matrix-span argument in §4 preserves invariant subspaces and trivial action on subquotients, so the specialized trivial multiplicity at $\ell_0$ is exactly $1+r$. At good places the characteristic polynomials of Frobenius are independent of $\ell$. Compare any two primes by deleting the same finite set. The pole formula therefore bounds $\dim V_\ell^{G_k}$ by $1+r$ for every $\ell$, and §3 gives the opposite inequality.

For an arbitrary member the same formula gives the explicit upper bound
$$\dim(V_\ell^{G_k}/C_r)\le \operatorname{pole}_{s=1} L^S(V_\ell,s)-(1+r).$$
The pole of the residual part is not computed here. A positive residual multiplicity does not construct an additional surface. The weight $-1$ Selmer statement has a different input from this weight-zero representation.

## 7. Exact difficulty for an unrestricted fourfold

Here assume a perfect ground field and rational divisor Tate for all needed varieties, as in the [prior work summary](README.md). For $t\in T=H^4(X)(2)^{G_k}$, the following are equivalent.

1. Some map $f:Y^3\to X$ from a smooth projective threefold has $f^*t\ne0$.
2. Some algebraic surface on $X$ has nonzero pairing with $t$.

For 1 ⇒ 2, hard Lefschetz writes $f^*t=hu$ with $u$ an invariant class of degree two on $Y$ and $h$ an ample class. By divisor Tate and the divisor index theorem there is a divisor class $e$ over the ground field with $\int_Y hue\ne0$. Nondegeneracy on invariant divisor classes follows by averaging the finite Galois action on the geometric Néron–Severi space. The projection formula gives a nonzero pairing with $f_*e$. For 2 ⇒ 1, use a smooth projective alteration of the surface times $\mathbf P^1$. The degree formula keeps the pairing nonzero. A finite separable extension can be handled by viewing its source as a ground-field scheme.

Nonprimitive fixed vectors are already detected by smooth ample sections. Thus universal primitive detection for this $X$ means exactly that the intersection map $T\to A^\vee$ is injective, where $A\subseteq T$ is the algebraic image. This is equivalent to **both** $A=T$ and nondegeneracy of the pairing on $T$. The latter condition is semisimplicity at eigenvalue one in the finite-field case. This identifies the circularity in trying to choose a detecting surface solely from the predicted pole count. It also explains why the family proof needs the geometric argument in §4.

## Verification boundary

* [Fourfold.lean](Fourfold.lean) checks the linear equivalence in §7, the rank and detection argument given the geometric matrix and dimension bound, and the two evaluations in §5.
* [Sextic.lean](Sextic.lean) checks the polynomial derivative system stated in §5. Identification of the derivatives, the geometric Jacobian criterion and the characteristic-zero transfer are in prose.
* The remaining geometry, monodromy and analytic discussion is not formalized. See [check.log](check.log) for all 12 local axiom audits, including the seven earlier lemmas. Run **sh check.sh** from this directory.

Related work includes [Otwinowska and Saito on monodromy with imposed subvarieties](https://arxiv.org/abs/math/0404469), [Thomas on nodal detection](https://arxiv.org/abs/math/0212216), and [Jiang's geometric support series](https://github.com/LabmemJiang/Arithmetic-Theory-of-Geometric-Support). The argument here uses invariant cycles and the cohomology of this particular fixed section. It does not claim that generic monodromy or the method of nodal sections is new.
