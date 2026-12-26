# Canonical weight, signs and descent from an elliptic alteration

**Pomirleanu Vlad-Andrei**

[Research files](https://github.com/sparklesviii23/solved-conjectures/tree/main/results/differential-geometry/bucharest-ov47-63-ornea-2024/report) · Partial result

## Abstract

On a compact strict locally conformally Kähler manifold of complex dimension $n$ and algebraic dimension $n-1$, the argument treats the third canonical-weight question under flatness of the canonical bundle. It also covers exact locally conformally Kähler forms in algebraic codimension one. The proof tracks the signs of the Lee periods and the ramification divisors in an elliptic alteration. The unrestricted higher-dimensional implication remains open.

## Introduction

### The problem

The canonical bundle records how complex volume forms change between coordinate charts. Its behavior constrains which locally conformally Kähler geometries can occur. The argument treats the case where algebraic dimension is one below complex dimension and separates the remaining higher-dimensional question.

### Method

A change of sign in the Lee convention reverses the weight assigned to the canonical bundle. Fixing the convention first makes it possible to compare the pullback with the two ramification divisors. Their orders along the branch locus determine whether a pole remains.

## Statement of the problem

**Question.** [Ornea–Verbitsky, Question 47.63](https://arxiv.org/abs/2208.07188), source text lines 34309–34334. The four parts have different signs. The argument considers compact connected strict LCK manifolds of complex dimension $n\ge2$ in the book's setting. The new result here is affirmative for part 3 in *every dimension with algebraic dimension $n-1$*. In fact flatness of the canonical bundle suffices there. The argument also covers exact LCK forms in algebraic codimension one without a canonical-bundle hypothesis. The unrestricted higher-dimensional part 3 remains unresolved.

## 1. Signs and the other parts

Use $d\omega=\theta\wedge\omega$, $dd^c=2i\partial\bar\partial$, and write $\theta=-d\log\varphi$ on the universal cover. The Kähler form $\widetilde\omega=\varphi\omega$ has the same positive character $\chi$ as $\varphi$. In the weight convention of book Claim 3.28, $K_M=L^a$ gives a nowhere-zero holomorphic volume form $\Omega$ upstairs with character $\chi^{-a}$. Comparing the two volume forms gives
\[
  \operatorname{Ric}(\omega)=-a\,d^c\theta+\tfrac12 dd^c u,\qquad
  u=\log\frac{i^{n^2}\Omega\wedge\bar\Omega}
                    {\varphi^{-2a}\omega^n} .
\]
This uses $\operatorname{Ric}=-i\partial\bar\partial\log\det g$. In particular $a<0$ gives the positive transverse sign. The detailed earlier arguments are in the archived OV47-63/proof.md, Sections 1–3 and 5. The argument records the conclusions and their justification to distinguish them from the new case below.

1. For the **fixed** $\omega_0=d^c\theta$ of the input normalized Vaisman metric, $\operatorname{Ric}(\omega')=-a\omega_0$ is obtained by prescribing the volume $e^{u+c}\omega^n$ with the normalizing constant $c$. The function $u$ is basic. Indeed its $dd^c$ is basic since the Ricci form is the transverse Ricci form. Its derivatives along the two canonical commuting holomorphic Killing fields are therefore pluriharmonic, hence constant and zero by compactness. The transverse volume theorem (book §32) gives a unique normalized Vaisman metric in the specified Lee class. With a variable $\omega_0'=d^c\theta'$ the equation instead requires a transverse positive Kähler–Einstein metric. For $S=\mathrm{Bl}_p\mathbf P^2$, the quotient of $K_S^\times$ by a positive contraction of factor $\lambda$ has potential the squared norm for a negatively curved Hermitian metric. It is Vaisman, and the tautological holomorphic volume scales by $\lambda$ while the potential scales by $\lambda^2$, giving $a=-1/2$. Its canonical foliation is the elliptic fibration over $S$. The canonical foliation is independent of the Vaisman metric, so a solution would give a positive Kähler–Einstein metric on $S$, contrary to Matsushima's obstruction from its nonreductive automorphism group. Even uniqueness can fail in that reading, since the potentials $|Az|^2$ on the scalar Hopf quotient give different metrics for positive Hermitian matrices $A^*A$ modulo scale, all solving the variable equation.
2. In the **preferred potential gauge** $\omega=dd^c\varphi/\varphi$, the equation as printed is $\operatorname{Ric}(\omega)=-s\,d^c\theta$ with $s>0$. Two solutions with fixed Lee class have $\varphi_2=e^f\varphi_1$ and $\log(\omega_2^n/\omega_1^n)=2sf$ after a constant adjustment. At a maximum of $f$ the second form is at most the first, and at a minimum the reverse holds. Hence $f=0$. All identity-component automorphisms preserve the metric by this uniqueness, so their group is a compact complex torus. The Lee class pairs nontrivially with its orbit loops. Otherwise the rational subspace annihilating the orbit loops contains arbitrarily close nonzero rational classes. These are represented by small closed perturbations of $\theta$, still giving positive automorphic potentials by the openness argument of book Theorem 12.30. The corresponding cyclic cover has a holomorphic homothetic flow with nontrivial homothety character by Theorem 15.17. This contradicts annihilation of all torus loops, since the lifted torus action would factor through the compact torus on that cover and could not scale a Kähler form nontrivially. Choose a real torus field $V$ with $\theta(V)\ne0$, rotating it in its complex line so $\theta(IV)=0$. Both pairings are constant by invariance. Then $V\varphi=-\theta(V)\varphi$ and $(IV)\varphi=0$. The cone criterion, or the Cartan calculation at the end of §2, makes the preferred metric Vaisman. If arbitrary conformal representatives are allowed the metric conclusion changes. For example take $K_S^{-1,\times}/\langle\lambda\rangle$ over a curve of genus at least two with a transverse metric not Kähler–Einstein. Here $a=1/2$. Rescale its Vaisman metric by $e^{u/(n+1)}$ using the displayed Ricci identity. This solves the required equation with $s=1/2$ and has nonconstant conformal factor, so is not Gauduchon and hence not Vaisman.
3. For $K_M=L^{-\alpha}$ with $\alpha>0$, the surface case follows by classification. Real $c_1(K_M)=0$ excludes exceptional curves and class VII surfaces of positive $b_2$. Negative Gauduchon degree of $K_M$ excludes torsion and nonzero pluricanonical sections, and also Inoue surfaces, whose canonical line has positive degree by the semipositive curvature model on the half-plane cover. The remaining Hopf surfaces admit potential. The higher-dimensional case treated below uses a different argument.
4. The answer is negative even as a question about existence of **any** Vaisman metric on the complex manifold. Take $A=\lambda(I+N)$ with $0<\lambda<1$ real and $N$ nonzero nilpotent. The linear Hopf quotient has potential and is not Vaisman by the linear Hopf criterion in the book. Its holomorphic volume scales by $\lambda^n$. If $q\in(0,1)$ is its potential character at the contracting generator, the required equality holds with $\alpha=n\log\lambda/\log q>0$, without an additional unitary character.

## 2. Elliptic descent for part 3

**Proposition.** Let $M$ be compact strict LCK with algebraic dimension $n-1$. Suppose either that $K_M$ is holomorphically flat or that $M$ contains no rational curves. Then $M$ admits a Vaisman metric and a positive automorphic potential in the original Lee class.

By the [Main Theorem of Ornea–Verbitsky–Vuletescu](https://arxiv.org/pdf/2606.27754), there are maps
\[
            M\xleftarrow{\ f\ } X\xrightarrow{\ p\ } Z
                      \xrightarrow{\ q\ } B ,
\]
where $f$ is a proper generically finite surjective holomorphic map between smooth compact manifolds, $p$ a modification, and $Z$ a principal elliptic bundle with fiber $E$ over a smooth projective manifold $B$. The argument works on a connected dominating component. Fix the real cohomology class $[\theta]$ of the original Lee form. Its pullback by $f$ is nonzero by the degree formula. Since $p$ induces an isomorphism on $H^1$, write it $p^*\xi$. One can see that isomorphism on fundamental groups by removing the image of the exceptional locus, of complex codimension at least two. The complement upstairs maps isomorphically to this open set and surjects on the upstairs fundamental group by general position.

The restriction of $\xi$ to the elliptic fiber is a fixed **nonzero** class, denoted by its invariant real representative $\beta$ on $E$. Indeed translations act trivially on cohomology. If this class vanished, the fundamental group sequence would give $\xi=q^*[\gamma]$ for a closed one-form on $B$. Conformally rescale $f^*\omega$ so its Lee form equals $(qp)^*\gamma$. Over the smooth fibration locus of $qp$, fiber integration of that form gives a function $F$ with $dF=F\gamma$. General fibers are unaffected by $p$ because the center has dimension at most $n-2$. They are not contained in the ramification divisor of $f$, so $F$ is positive on a dense open set. Hence $\gamma=d\log F$ there, and its periods vanish on $B$ because loops can avoid the proper analytic exceptional set. This would give $f^*[\theta]=0$.

Choose an invariant real vector field $V$ on $E$ with $\beta(V)\ne0$ and $\beta(IV)=0$. It induces a global real holomorphic vertical vector field on $Z$. In what follows use its holomorphic $(1,0)$ component when differentiating meromorphic maps. Pull the field up through $p$ meromorphically and apply $df$, giving a meromorphic section $S$ of $f^*TM$.

**Agreement over different sheets.** The algebraic dimension of $X$ is $n-1$, since meromorphic functions on a proper generically finite cover are algebraic over the downstairs field by their symmetric functions. Every meromorphic function on $X$ is constant along general fibers of $qp$. Otherwise it would provide an additional independent function over the field of the projective base of dimension $n-1$. At a general point of $M$ choose $n-1$ meromorphic functions with independent differentials, from an algebraic reduction. The images of all general elliptic fibers through the different preimages of this point lie locally in the same smooth one-dimensional level. Thus their irreducible compact image curves coincide, by analytic continuation. The normalization of that curve is elliptic. In fact it receives a nonconstant map from $E$, so has genus at most one, and genus zero is impossible because the pullback of $[\theta]$ is nonzero. The maps of $E$ to the normalization are therefore unramified isogenies up to translation.

On the normalized elliptic curve take the invariant real representative of the pulled-back Lee class. Its pullbacks by all these maps are exactly $\beta$, by uniqueness of the invariant representative on a torus. This form and its complex rotation are linearly independent. Their two evaluations determine the pushed-forward real vector uniquely, so $S$ gives the same vector on every sheet. It descends on a dense open set to a holomorphic field $W$ on $M$. It descends meromorphically everywhere by taking the trace divided by the generic degree in local frames.

**Removing poles.** In the flat-canonical case choose a holomorphic identification $K_M\simeq L$ with a flat line here denoted by $L$ (for the question it is the appropriate negative power of the weight line). Since $p$ induces an isomorphism on fundamental groups, $f^*L$ is the pullback of a flat holomorphic line $L_Z$ on $Z$. The Jacobian of $f$ is a holomorphic section of $K_X\otimes p^*L_Z^*$. Away from the exceptional locus of $p$ it gives a section of $K_Z\otimes L_Z^*$, extending over the center by Hartogs. Pulling this section back as a top form recovers the Jacobian of $f$ by identity on the common open set. In particular its ramification divisor satisfies
\[
                         R_f\ge R_p .
\]
The pole divisor of the lift of $V$ is bounded by $R_p$ by the adjugate formula for $(dp)^{-1}$. The same bound holds for $S$. At a general point of any downstairs divisor, $f$ is finite, and over it a component of ramification index $e$ has Jacobian order $e-1$. Any pole of a coefficient of $W$ there would pull back to order at least $e$, impossible. Thus $W$ has no divisorial poles and extends holomorphically.

In the no-rational-curves case the meromorphic map $f p^{-1}:Z\dashrightarrow M$ is holomorphic. For example resolve the indeterminacy by successive smooth blowups. Each last blowup fiber is projective space and its image must be a point, so one descends successively by properness, connected fibers and normality. In this case $S$ is the pullback of the derivative of that holomorphic map applied to $V$, so it has no poles at all. The same descent argument applies.

**Integrating the field.** The real and complex-rotated fields are complete on compact $M$ and commute, giving a holomorphic $\mathbf C$-action. On general image curves their flows are the images of translations on $E$. Each period of $E$ therefore acts trivially on a dense set and hence everywhere. This gives a holomorphic elliptic action, possibly with finite kernel. Its orbit Lee periods are those of $\beta$ on a general fiber.

Average the Lee form over this compact torus and make the corresponding conformal change of the LCK metric. The class is unchanged since the torus is connected. Average that metric with its now fixed Lee form, obtaining an invariant LCK pair $(\omega',\theta')$. Invariance and closedness give constant values $\theta'(W)=c\ne0$, $\theta'(IW)=0$ for the real generator and its rotation by the choice of $V$. On the universal cover write $\Omega_K=e^{-f_0}\omega'$ with $df_0=\theta'$. For the lifted fields
\[
 \mathcal L_W\Omega_K=-c\Omega_K,\qquad
 \mathcal L_{IW}\Omega_K=0,\qquad
 F=\Omega_K(W,IW)>0 .
\]
Cartan's formula yields $dF=c\,\iota_{IW}\Omega_K$, $d^cF=-c\,\iota_W\Omega_K$ and $dd^cF=c^2\Omega_K$. Thus $F/c^2$ is the required positive automorphic potential in the same class. Moreover $dF=-c\,g_K(W,\cdot)$, so for the metric $c^2g_K/F$ its Lee field is $W/c$, Killing by the two scaling laws. A Killing vector with closed dual one-form is parallel. This proves the proposition.

For exact LCK in the sense $\omega=(d-\theta\wedge)\eta$, every map from $\mathbf P^1$ is constant. Otherwise the pullback Lee form is exact and the positively rescaled pullback of $\omega$ is exact with strictly positive integral. This verifies the asserted additional case.

## 3. Remaining gap and verification

For part 3 the flat canonical condition alone need not put a manifold in algebraic codimension one. In particular the alteration and its elliptic generator have no established analogue here in algebraic dimension at most $n-2$. The numerical sign obstruction persists. By [Gentili–Otiman, Theorem 1.1](https://arxiv.org/abs/2612.03955), $d^c\theta$ pairs positively with every Gauduchon metric to power $n-1$, so for $a=-\alpha<0$ the displayed Ricci formula excludes pseudoeffectivity of $K_M$. That pairing does not furnish a strictly plurisubharmonic potential. A further problem is whether the canonical-character condition forces a nontrivial holomorphic flow with nonzero Lee period when there is no elliptic reduction.

The cited source specifies the signs in the four questions. The principal-bundle alteration is the Main Theorem on page 4 of the linked paper. The new pole calculation is local. In coordinates at the generic point of a branch divisor the order comparison is precisely $e>e-1$, with $R_f-R_p$ effective by the Hartogs argument.

## References and supporting material

Liviu Ornea, Misha Verbitsky, *Principles of Locally Conformally Kähler Geometry (v6), Chapter 47* (2024), [arXiv:2208.07188](https://arxiv.org/abs/2208.07188).

[Problem statement](../problem.md) · [Earlier material](../proof.md)
