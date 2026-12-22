# Proofs

## 0. Setting

Sources: A. Yavari and A. Golgoon, arXiv:1807.10403 (called YG), and F. Sozio, A. Golgoon and A. Yavari, arXiv:2101.00697 (called SGY). Equation numbers with these letters refer to those arXiv versions. The numbers in the journals can differ: Conjecture 5.11 of YG is Conjecture 1 in the journal.

**Bodies.** The physical body $`B`$ in $`\mathbb R^n`$ has a cavity with a surrounding cloak $`C`$, which is connected. A one-to-one map $`\Xi:B\to\tilde B`$ shrinks the cavity to a small hole. It is $`C^1`$ in the cloak with an invertible gradient, and continuous up to the boundary. It is the identity outside $`C`$ and on the outer boundary of $`C`$. The sources also require $`\nabla\Xi=I`$ on that boundary. This second condition is used only for the examples in Theorem 2. No condition is set on the shapes. As in the sources, the reference states of both bodies are free of stress and hyperstress. Put $`F=\nabla\Xi`$, $`J=\det F`$ and $`M=F^{-1}`$. All components are Cartesian, so the shifter of the sources is the identity matrix, and displacements transform as $`\tilde U=U\circ\Xi^{-1}`$.

**Generalized Cosserat solid.** The body has a displacement $`U`$ and $`m`$ director displacements $`\mathfrak U_1,\dots,\mathfrak U_m`$ (the sources use $`m=n`$). Put $`Z=(Z_0,\dots,Z_m)=(\nabla U,\nabla\mathfrak U_1,\dots,\nabla\mathfrak U_m)`$. The energy density is $`\tfrac12 Z\cdot\mathbb D Z`$. The symmetric operator $`\mathbb D`$ contains the constants $`\mathbb A,\mathbb B,\mathbb C`$. As in YG (footnote 30), the energy does not depend on the directors themselves. In the virtual body the directors $`\tilde D_i`$ are uniform. In the physical body the directors $`D_i(X)`$ can vary in the cloak, and $`K_i=\nabla D_i`$ is unknown there. Outside the cloak the two bodies are the same, including their directors.

**Balance of angular momentum.** Put $`M_0=M`$ and $`M_i=K_iM`$ for $`i\ge1`$. Contract (YG 5.100) with a skew matrix $`\Omega`$ and remove the invertible factor $`F^{-1}`$ on the index $`\tilde B`$. The equations become

```math
\tilde{\mathbb D}\,(\Omega M_0,\Omega M_1,\dots,\Omega M_m)=0\qquad\text{for every skew }\Omega. \tag{1}
```

For $`n=m=3`$ these are the 108 equations of the source. They have a direct meaning. In a rigid rotation of the physical body, $`U=\Omega X`$ and $`\mathfrak U_i=\Omega D_i`$. The image of this motion in the virtual body has the gradients in (1). Thus (1) says that a rigid rotation of the physical body causes no stress and no hyperstress. (For anisotropic constants, (1) follows from YG 5.81 and 5.85. In YG 5.84 and 5.100 one term has the two index pairs of $`\mathbb B`$ interchanged. This has no effect for the isotropic constants YG 5.105.)

**Positive energy.** The energy cannot be positive for every $`Z\ne0`$, because a rigid rotation $`Z=(\Omega,0,\dots,0)`$ of the virtual body has zero energy by (YG 5.99). "Positive-definite" therefore means that the energy is positive for every other $`Z`$:

```math
Z\cdot\tilde{\mathbb D}Z\ge0,\quad\text{with equality only for }Z=(\Omega,0,\dots,0),\ \Omega\text{ skew}. \tag{2}
```

For $`Z=(Z_0,0,\dots,0)`$ this gives the conditions $`\mu>0`$, $`3\lambda+2\mu>0`$ of the source.

**Lemma 1.** Let $`n\ge2`$. If $`\Omega P`$ is skew for every skew $`\Omega`$, then $`P=pI`$.

*Proof.* For each vector $`x`$ and each skew $`\Omega`$, $`0=x\cdot\Omega Px=-(\Omega x)\cdot Px`$. The vectors $`\Omega x`$ fill the space orthogonal to $`x`$. Thus $`Px`$ is parallel to $`x`$ for every $`x`$, and $`P=pI`$. ∎

**Lemma 2.** Let $`n\ge2`$. Let $`\Xi`$ be $`C^1`$ on the connected set $`C`$, continuous up to the boundary, with $`\nabla\Xi=a(X)I`$. If $`\Xi`$ fixes two different points, then $`\Xi`$ is the identity.

*Proof.* For $`j\ne i`$, $`\partial_j\Xi_i=0`$. Locally $`\Xi_i`$ depends only on $`X_i`$, and so does $`a=\partial_i\Xi_i`$. This is true for each $`i`$, so $`a`$ is locally constant, and constant because $`C`$ is connected. Thus $`\Xi=aX+c`$. Two fixed points give $`a=1`$ and $`c=0`$. ∎

## 1. No cloak for positive energy (Conjecture 5.11 of YG)

**Theorem 1.** Let $`n\ge2`$, let the number of directors $`m`$ be arbitrary, and let the virtual body satisfy (2) at each point. If (1) is true in $`C`$, then $`\Xi`$ is the identity and the directors of the physical body are uniform in $`C`$. The virtual body can be anisotropic and non-uniform.

*Proof.* Fix a point and a skew $`\Omega`$. By (1), $`Z=(\Omega M_0,\dots,\Omega M_m)`$ has zero energy. By (2), $`\Omega M_0`$ is skew and $`\Omega M_i=0`$ for $`i\ge1`$. This is true for every $`\Omega`$. Lemma 1 gives $`M=pI`$. The equations $`\Omega M_i=0`$ for every $`\Omega`$ give $`M_i=0`$, so $`K_i=0`$. Here $`p\ne0`$, so $`\nabla\Xi=p^{-1}I`$. Lemma 2 applies because $`\Xi`$ is the identity on the outer boundary of $`C`$. ∎

For $`n=m=3`$ and an isotropic virtual body this is Conjecture 5.11 of YG, for each shape of the cavity and of the cloak. For $`n=2`$ it gives Proposition 5.7 of YG again. The proof does not use the compatibility of the directors, or the condition $`F=I`$ on the outer boundary. YG observed after (5.109) that the transformation keeps the energy positive. The step added here is to apply this to a rigid rotation.

## 2. Which materials escape

The next result removes the sign conditions. Let $`n=3`$ and let the virtual body be isotropic with the constants (YG 5.105). Such an operator acts separately on the trace, the symmetric traceless part and the skew part. With row and column 0 for the displacement, define the symmetric $`(m+1)\times(m+1)`$ matrices

```math
\begin{aligned}
T&=\begin{pmatrix}3\lambda+2\mu&3b_1+2b_2\\ \cdot&3c_1+c_2+c_3\end{pmatrix},\quad
S=\begin{pmatrix}2\mu&2b_2\\ \cdot&c_2+c_3\end{pmatrix},\quad
N=\begin{pmatrix}0&0\\ 0&c_2-c_3\end{pmatrix}.
\end{aligned}
```

Here $`b_1,b_2`$ are rows with $`m`$ entries and $`c_1,c_2,c_3`$ are $`m\times m`$ matrices. Condition (2) is true if and only if $`T`$, $`S`$ and the block $`c_2-c_3`$ are positive-definite. Write $`(SM)_\alpha=\sum_\beta S_{\alpha\beta}M_\beta`$, and the same for $`T`$ and $`N`$.

**Lemma 3.** Equations (1) are true if and only if, for each $`\alpha=0,\dots,m`$,

```math
(SM)_\alpha=s_\alpha I,\qquad (TM)_\alpha\ \text{is symmetric},\qquad (NM)_\alpha=0 .
```

*Proof.* Equations (1) say that, for each $`\Omega`$ and $`\alpha`$, the matrix $`\Omega(SM)_\alpha`$ has no symmetric traceless part, $`\Omega(TM)_\alpha`$ has no trace, and $`\Omega(NM)_\alpha`$ has no skew part.

*Trace.* $`\mathrm{tr}(\Omega P)=0`$ for every skew $`\Omega`$ if and only if $`P`$ is symmetric.

*Symmetric traceless part.* Let the symmetric part of $`\Omega P`$ be $`c(\Omega)I`$ for each $`\Omega`$. In three dimensions $`\Omega`$ has a unit axis $`x`$ with $`\Omega x=0`$. Then $`c(\Omega)=x\cdot\Omega Px=-(\Omega x)\cdot Px=0`$. So $`\Omega P`$ is skew for every $`\Omega`$, and Lemma 1 gives $`P=pI`$. The converse is clear.

*Skew part.* Let $`\Omega P`$ be symmetric for each $`\Omega`$, so $`\Omega P=-P^{\mathsf T}\Omega`$. For $`\Omega\neq0`$ with axis $`x`$, $`\Omega Px=-P^{\mathsf T}\Omega x=0`$, so $`Px`$ is parallel to $`x`$. This is true for each $`x`$, so $`P=pI`$. Then $`\Omega P=p\,\Omega`$ is symmetric only for $`p=0`$. ∎

**Theorem 2.** Let $`n=3`$ and let the virtual body be isotropic and uniform, with real constants of any sign.

1. If $`S`$ is nonsingular, then (1) forces $`\Xi`$ to be the identity.
2. A map $`\Xi\ne\mathrm{id}`$ that satisfies (1) for some director field exists only if there is a vector $`v=(1,v_1,\dots,v_m)`$ with $`Sv=0`$ and $`Nv=0`$.
3. If such a $`v`$ exists, then each cloaking map with symmetric $`F`$, that is, locally $`\Xi=\nabla\varphi`$, satisfies (1) with the directors

```math
D_i(X)=\tilde D_i+v_i\,(X-\Xi(X)),\qquad i=1,\dots,m. \tag{3}
```

4. If also $`Tv=0`$, then each cloaking map satisfies (1) with the directors (3). If no such $`v`$ has $`Tv=0`$, then (1) forces $`F`$ to be symmetric.

*Proof.* Assume (1) and use Lemma 3. Let $`\ell`$ be a linear function on matrices with $`\ell(I)=0`$, and put $`v_\alpha=\ell(M_\alpha)`$. Then $`Sv=0`$ and $`Nv=0`$.

If $`\Xi`$ is not the identity, then by Lemma 2 there is a point where $`M`$ is not a multiple of $`I`$. Take $`\ell(\cdot)=\langle M',\cdot\rangle/|M'|^2`$, where $`M'\neq0`$ is the traceless part of $`M`$. Then $`v_0=1`$. This proves part 2. It also proves part 1, because a nonsingular $`S`$ has no such $`v`$.

If $`F`$ is not symmetric at some point, then $`M`$ is not symmetric there. Take $`\ell(\cdot)=\langle M'',\cdot\rangle/|M''|^2`$, where $`M''\neq0`$ is the skew part of $`M`$. Again $`\ell(I)=0`$ and $`v_0=1`$. Moreover $`\ell`$ is zero on symmetric matrices, so $`Tv=0`$. This proves the second sentence of part 4.

Conversely, let $`v`$ exist and use (3). Then $`K_i=v_i(I-F)`$ and $`M_i=v_i(M-I)`$. With $`\delta_\beta=1`$ for $`\beta=0`$ and $`0`$ otherwise, $`M_\beta=v_\beta(M-I)+\delta_\beta I`$. Thus $`(SM)_\alpha=S_{\alpha0}I`$ and $`(NM)_\alpha=N_{\alpha0}I=0`$. Also $`(TM)_\alpha=(Tv)_\alpha(M-I)+T_{\alpha0}I`$. This matrix is symmetric if $`M`$ is symmetric or $`Tv=0`$. Lemma 3 gives (1). ∎

The directors (3) meet the other conditions of the source. The matrices $`K_i`$ are the gradients of the fields $`D_i`$, so (YG 5.101) is true. On the outer boundary $`\Xi=\mathrm{id}`$ and $`F=I`$, so $`D_i=\tilde D_i`$ and $`K_i=0`$ there. They are linearly independent if the uniform directors $`\tilde D_i`$ are large enough: with $`m=3`$ and $`\tilde D=(\tilde D_1,\tilde D_2,\tilde D_3)`$, the determinant is $`\det\tilde D\,\bigl(1+v'\cdot\tilde D^{-1}(X-\Xi)\bigr)`$, where $`v'=(v_1,v_2,v_3)`$.

**Corollary.** If the director constants $`\mathbb C`$ are positive-definite, then the only exceptions are the materials with $`\mu=0`$ and $`b_2=0`$. *Proof.* $`Nv=0`$ and $`c_2-c_3>0`$ give $`v'=0`$. Then $`Sv=0`$ means $`\mu=0`$ and $`b_2=0`$. ∎

For $`\mu=0`$ the displacement part of the virtual body is an acoustic fluid. This case is known: with symmetric $`F`$ it is the pentamode acoustic cloak of Norris (2008), and YG describe it in Remark 4.10. The other exceptions, with $`v'\neq0`$, have a motion $`\mathfrak U_i=v_iU`$ that costs no shear energy. So the positive energy in the conjecture cannot simply be deleted, but only the shear part of it is needed.

**Proposition 1 (energy of a rigid rotation).** Let $`n=3`$, let the virtual body be isotropic and let (2) be true. Write $`M=pI+H+W`$ with $`H`$ symmetric traceless and $`W`$ skew. Let $`E_1,E_2,E_3`$ be the unit rotation generators. For every choice of directors, the sum over these three rotations of the stored energy, per unit volume of the virtual body, is at least

```math
\mu_{\rm eff}\left(\tfrac32|H|^2+\tfrac56|W|^2\right),\qquad \mu_{\rm eff}=\mu-2\,b_2\,(c_2+c_3)^{-1}\,b_2^{\mathsf T}>0 .
```

*Proof.* The trace and skew parts of the energy are not negative. In the symmetric traceless part, minimize over the director terms. The result is $`\tfrac12(2\mu_{\rm eff})|\cdot|^2`$, where $`2\mu_{\rm eff}`$ is the Schur complement of $`c_2+c_3`$ in $`S`$. So the energy for $`E_k`$ is at least $`\mu_{\rm eff}|\mathrm{dev\,sym}(E_kM)|^2`$. Direct expansion gives $`\sum_k|\mathrm{dev\,sym}(E_kM)|^2=\tfrac32|H|^2+\tfrac56|W|^2`$. ∎

For two directors, the condition $`\mu_{\rm eff}=0`$ is the relation (YG 5.190) that the source found in two dimensions. Theorem 2 is the three-dimensional form of the relations (YG 5.190) and (YG 5.191). Proposition 1 shows how strongly a proposed cloak violates the balance of angular momentum at each point.

## 3. Gradient solids (Conjecture 4.4 of SGY)

In SGY the energy depends on $`\nabla U`$ and $`\nabla\nabla U`$. The virtual body is isotropic and can be non-centrosymmetric. Its constants are $`\lambda,\mu`$, one chiral constant $`\tilde b_0`$, and sixth-order constants. Positive energy requires $`\mu>0`$ and $`3\lambda+2\mu>0`$. Put $`Y=\Xi^{-1}`$.

**A correction to the chiral constants.** The tensor $`\tilde{\mathbb B}^{aAbBC}`$ printed in (SGY 4.25) is not symmetric in $`(B,C)`$, but (SGY 3.10) requires this symmetry. The symmetric part in $`(B,C)`$ gives the same energy and the correct stress. Part 1 of the next theorem is true for both tensors. For part 1, the two cases differ only in one number: $`\beta=8\tilde b_0`$ for the printed tensor and $`\beta=5\tilde b_0`$ for the corrected tensor.

**Two models.** SGY omit displacement derivatives of order three and higher in the stress. This is called the reduced model here. The complete model keeps them. Its stress is $`P^{aA}=\partial W/\partial U_{a,A}-H^{aAM}{}_{,M}`$ (SGY 3.7), with the hyperstress $`H`$. The isotropic sixth-order energy has five constants $`a_1,\dots,a_5`$:

```math
W_6=a_1U_{k,ii}U_{j,kj}+a_2U_{j,ij}U_{k,ik}+a_3U_{k,ii}U_{k,jj}+a_4U_{k,ij}U_{k,ij}+a_5U_{k,ij}U_{i,kj} .
```

**Theorem 3.** Let $`n=3`$, $`\mu\neq0`$ and $`3\lambda+2\mu\ne0`$. The other constants can have any sign.

1. *Reduced model.* Let $`\Xi`$ and $`Y`$ be $`C^2`$ in the cloak. Assume the transformation rules (SGY 4.7) and the balance laws (SGY 4.8). Then $`\Xi`$ is the identity.
2. *Complete model.* Let $`\Xi`$ and $`Y`$ be $`C^3`$ in the cloak, and use the corrected tensor. Assume that the complete stress transforms by the same rule, $`\tilde P=J^{-1}PF^{\mathsf T}`$, and assume the balance laws (SGY 4.8). If $`\tilde b_0\neq0`$, then $`\Xi`$ is the identity. This is also true for $`\tilde b_0=0`$ if $`2(a_3+a_4)\neq\tfrac12a_1+a_5`$.

An isotropic solid is non-centrosymmetric exactly if $`\tilde b_0\neq0`$. So part 2 gives Conjecture 4.4 also for the complete model, and part 1 gives it for the model of SGY.

*Proof of part 1.* **Step 1: twenty-seven equations.** By (SGY 4.12), $`\mathbb A^{aAbB}=\mathbb B^{bBaAM}{}_{|M}+\mathsf A^{aAbB}`$. By (SGY 4.8) and the major symmetry (SGY 3.10) of $`\mathbb A`$, both $`\mathbb A^{aAbB}`$ and $`\mathbb B^{bBaAM}`$ have no part that is skew in $`(b,B)`$. Therefore

```math
\mathsf A^{aA[bB]}=0. \tag{4}
```

The meaning is again that a rigid rotation of the physical body causes no stress. Insert (SGY 4.15) in (4), contract with a skew $`\Omega`$, and remove the invertible factor $`J F^{-1}`$. The result is that the virtual stress of the displacement $`\Omega Y`$ is zero. Write $`\Omega Y=\omega\times Y=:U_\omega`$. The symmetric part of this stress gives

```math
\lambda\,(\mathrm{div}\,U_\omega)\,I+2\,\mathrm{sym}\nabla\left(\mu U_\omega-\beta\,\mathrm{curl}\,U_\omega\right)=0\qquad\text{for every }\omega\in\mathbb R^3. \tag{5}
```

**Step 2: $`M`$ is symmetric.** The trace of (5) is $`(3\lambda+2\mu)\,\mathrm{div}\,U_\omega=0`$. But $`\mathrm{div}(\omega\times Y)=-\omega\cdot\mathrm{curl}\,Y`$. So $`\mathrm{curl}\,Y=0`$, and $`M=\nabla Y`$ is symmetric.

**Step 3: $`Y`$ is affine.** By (5), the $`C^1`$ field $`V_\omega=\mu U_\omega-\beta\,\mathrm{curl}\,U_\omega`$ has $`\mathrm{sym}\nabla V_\omega=0`$. The virtual cloak is connected, so $`V_\omega=p(\omega)+q(\omega)\times x`$, where $`p`$ and $`q`$ are linear in $`\omega`$. Also $`\mathrm{curl}(\omega\times Y)=(\mathrm{tr}\,M)\,\omega-M\omega`$. Take the scalar product with a vector $`\omega'`$:

```math
\mu\,(\omega\times Y)\cdot\omega'-\beta\left[(\mathrm{tr}\,M)\,\omega\cdot\omega'-\omega'\cdot M\omega\right]=\left[p(\omega)+q(\omega)\times x\right]\cdot\omega' .
```

The bracket with $`\beta`$ is symmetric in $`(\omega,\omega')`$, because $`M`$ is symmetric. The first term is skew. The skew part of the equation gives $`\mu(\omega\times Y)\cdot\omega'`$ as an affine function of $`x`$. Since $`\mu\ne0`$, $`Y`$ is affine.

**Step 4.** Now $`M`$ is constant, so $`\mathrm{curl}\,U_\omega`$ is constant, and (5) becomes $`2\mu\,\mathrm{sym}(\Omega M)=0`$ for every skew $`\Omega`$. Lemma 1 gives $`M=pI`$, and Lemma 2 gives $`\Xi=\mathrm{id}`$. ∎

*Proof of part 2.* By (SGY 4.8), a rigid rotation $`U=\Omega X`$ of the physical body has zero complete stress. By the transformation rule, the complete stress of $`U_\omega=\omega\times Y`$ in the virtual body is zero for each $`\omega`$. Put $`d=\mathrm{div}\,U_\omega`$ and $`c=\mathrm{curl}\,U_\omega`$. Direct calculation gives this stress as

```math
\begin{aligned}
P_{ij}={}&\lambda d\,\delta_{ij}+\mu(U_{i,j}+U_{j,i})-\tilde b_0\,(8c_{i,j}+2c_{j,i}+4\varepsilon_{ijk}d_{,k})\\
&-c_1\delta_{ij}\Delta d-c_2d_{,ij}-c_3\Delta U_{i,j}-c_4\Delta U_{j,i},
\end{aligned} \tag{6}
```

with $`c_1=\tfrac12a_1+a_2`$, $`c_2=a_1+a_2+a_5`$, $`c_3=2(a_3+a_4)`$ and $`c_4=\tfrac12a_1+a_5`$. (These four numbers are not the director constants in Theorem 2.) The equations are linear with constant coefficients, so all derivatives below can be taken in the sense of distributions. Put $`r=\mathrm{curl}\,Y`$, $`s=\mathrm{div}\,Y`$ and $`k=c_3-c_4`$. Take the axial vector $`\varepsilon_{ipq}P_{pq}`$ of (6) for $`\omega=e_j`$. It is zero for each $`i,j`$:

```math
6\tilde b_0(\varepsilon_{ilj}s_{,l}-r_{i,j})+8\tilde b_0\,r_{j,i}+k(\delta_{ij}\Delta s-\Delta Y_{i,j})=0. \tag{7}
```

*Step A.* The trace of (7) is $`2k\Delta s=0`$. The curl of (7) in the index $`i`$, followed by the trace, is $`-12\tilde b_0\Delta s=0`$. Since $`\tilde b_0`$ and $`k`$ are not both zero, $`\Delta s=0`$.

*Step B.* This step shows $`\Delta r=0`$. If $`\tilde b_0\ne0`$, take the curl of (7) in the index $`j`$ and use $`\Delta s=0`$. The result is $`\nabla(8\,\mathrm{curl}\,r-6\nabla s)=0`$. So $`\mathrm{curl}\,r-\tfrac34\nabla s`$ is constant, and its curl gives $`-\Delta r=\mathrm{curl}\,\mathrm{curl}\,r=0`$. If $`\tilde b_0=0`$, then (7) gives $`\nabla\Delta Y=0`$, and again $`\Delta r=0`$.

*Step C.* Because $`d=-\omega\cdot r`$, Step B gives $`\Delta d=0`$. The trace of (6) is then $`(3\lambda+2\mu)d=0`$. So $`r=0`$, $`M=\nabla Y`$ is symmetric, and $`\Delta Y=\nabla s`$.

*Step D.* If $`\tilde b_0\neq0`$, Step B with $`r=0`$ shows that $`\nabla s`$ is constant. So $`\Delta Y_{i,j}=0`$, and (7) becomes $`6\tilde b_0\varepsilon_{ilj}s_{,l}=0`$. Thus $`\nabla s=0`$ and $`\Delta U_\omega=\omega\times\nabla s=0`$. The symmetric part of (6) is now (5) with $`\beta=5\tilde b_0`$, and Steps 3 and 4 above give $`\Xi=\mathrm{id}`$. If $`\tilde b_0=0`$, then $`\nabla\Delta Y=0`$, so $`\nabla\Delta U_\omega=0`$. The symmetric part of (6) is $`2\mu\,\mathrm{sym}\nabla U_\omega=0`$, and Step 4 gives $`\Xi=\mathrm{id}`$. ∎

**Relation to the equations of SGY.** SGY use only the part of (4) that is also skew in $`(a,A)`$. This gives nine equations. For $`\tilde b_0\neq0`$, 18 of the 27 equations in (4) are independent for the printed tensor, and 26 for the corrected one. SGY remark after (4.17) that the major symmetry of $`\mathbb A`$ gives no additional useful equation. This is not so for the components in (4), because there the derivative of $`\mathbb B`$ is zero.

For $`\tilde b_0=0`$, part 1 gives the three-dimensional part of Proposition 5.3 of YG.

**The remaining case.** For $`\tilde b_0=0`$ and $`c_3=c_4`$ in the complete model, zero stress in the cloak is not sufficient. For example, let $`(a_1,\dots,a_5)=l^2\mu\,(2,10,0,\tfrac12,0)`$, which gives a positive energy with $`c_3=c_4=l^2\mu`$. Each map $`Y=x+\nabla\phi`$ with $`\Delta\phi=\phi/l^2`$ then gives zero stress for every $`\omega\times Y`$. This case is centrosymmetric and is not part of Conjecture 4.4. Theorem 4 includes it, because it also uses the fields outside the cloak.

## 4. A principle that does not depend on the material model

The next theorem uses no formula for the transformed constants, and no derivative is omitted. It has three assumptions.

* **(a) Objectivity.** In the physical body and in the virtual body, a rigid translation or a rigid rotation, in which the directors turn with the body, is a static solution that leaves the cavity or the hole free of loads. This is true in particular if such a motion causes no stress and no hyperstress.
* **(b) Equivalence.** The cloaking transformation changes each static solution of the physical body with a free cavity into a static solution of the virtual body with a free hole. Outside the cloak the bodies are the same, including their directors, and the two solutions are the same. The displacement changes as $`\tilde U=G\,(U\circ\Xi^{-1})`$, where $`G(\tilde X)`$ is an invertible matrix with $`G=I`$ outside the cloak. In the sources $`G=I`$ everywhere.
* **(c) Uniqueness.** If a static solution of the virtual body leaves the hole free and is zero outside the cloak, then its displacement is zero.

**Lemma 4.** Let the virtual body be connected, and let the region outside the cloak have a nonempty interior. Then (c) is true in each of these cases.

1. The static energy is a non-negative quadratic form in the displacement, the director displacements and their gradients of any order, it is zero only if the displacement is a rigid motion, and the principle of virtual work holds.
2. The virtual body is uniform and its static equations are an elliptic system. In this case the condition on the hole is not necessary.

*Proof.* Case 1. Use the solution itself as the test field in the principle of virtual work. It has no loads on the hole and it is zero outside the cloak, so its total energy is zero. The displacement is a rigid motion that is zero on an open set, so it is zero.

Case 2. Solutions of an elliptic system with constant coefficients are real-analytic. An analytic field that is zero on an open part of a connected body is zero. ∎

*Examples for case 2.* For a uniform generalized Cosserat solid with (2), let $`k\neq0`$ be real and take gradients $`u\otimes k`$ and $`a_i\otimes k`$. Zero energy requires $`a_i=0`$ and $`u\otimes k`$ skew, so $`u=0`$, and the system is elliptic. For a uniform gradient solid, the terms of highest order have the energy $`\tfrac12(u\otimes k\otimes k)\cdot\tilde{\mathbb C}(u\otimes k\otimes k)`$. This is positive for $`u\ne0`$ if $`\tilde{\mathbb C}`$ is positive-definite, so the system is elliptic.

**Theorem 4.** If (a), (b) and (c) are true, then $`G=I`$ and $`\Xi`$ is the identity.

*Proof.* Let $`R(X)=t+\omega\times X`$ be a rigid motion of the physical body. By (a) and (b), its image is a static solution of the virtual body with a free hole, and outside the cloak it is the rigid motion $`R`$. By (a), the rigid motion $`R`$ of the virtual body is also a static solution with a free hole. By (c), the difference has zero displacement. Thus $`G(\tilde X)\,R(\Xi^{-1}(\tilde X))=R(\tilde X)`$ for each $`\tilde X`$ and each $`R`$. Translations give $`Gt=t`$ for each $`t`$, so $`G=I`$. Rotations then give $`\omega\times\Xi^{-1}(\tilde X)=\omega\times\tilde X`$ for each $`\omega`$, so $`\Xi^{-1}(\tilde X)=\tilde X`$. ∎

In words: turn the complete physical body, with its cloak, as a rigid object. The point at $`X`$ moves by $`\omega\times X`$. A perfect cloak must show the motion of the point $`\Xi(X)`$ of a solid without a cavity, which is $`\omega\times\Xi(X)`$. These are equal only if $`\Xi(X)=X`$.

**Consequences.** By case 2 of Lemma 4, Theorem 4 gives both conjectures again, as a statement about equivalent boundary-value problems. For Cosserat solids, (b) follows from the rules of YG for traction and micro-traction. For gradient solids, (b) includes the continuity of traction and double traction across the outer boundary of the cloak, and SGY do not state the second condition. Theorem 3 does not need it. Theorem 4 also applies to classical elasticity, to gradient solids of higher order, and to Cosserat solids with rigid directors, also if the energy depends on the micro-rotation itself.

**What is not excluded.** The theorem gives no conclusion if one of the assumptions is false. Examples are a solid that is anchored to the ground or driven by external torques (not (a)), a cavity surface that carries a load, for example a cavity held open by pressure (not (a)), a background with zero-energy modes such as a fluid (not (c)), approximate cloaking (not (b)), and an equivalence at one nonzero frequency only (not (b), which is about static solutions).
