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

**If an assumption is false.** The theorem gives no conclusion in these cases: a solid that is held by a support or by external torques (not (a)), a cavity surface with a load that keeps its direction (not (a)), a background in which some nonzero displacement inside the cloak costs no energy, such as a fluid (not (c)), approximate cloaking (not (b)), and equivalence at nonzero frequencies only (not (b), which is about static solutions). The next section studies these cases, except loads that keep their direction, which are only discussed in the remark after Theorem 5. An initial stress that is in equilibrium without external loads is not an exception (Theorem 5). A coating that hides the cavity only for an observer outside, without the relation (b) in the cloak, is also not excluded.

## 5. What each exception costs

Theorem 4 gives no conclusion if one of its assumptions is false. This section finds what occurs in most of these cases. The virtual body is now a uniform classical elastic solid in three dimensions. Its energy for the strain $`E`$ is a quadratic form $`\tilde W(E)`$, with $`\tilde W(E)>0`$ for $`E\neq0`$, and its density is $`\tilde\rho`$. Put $`s=\omega^2`$ for the squared frequency.

**The ideal cloak.** Let $`M=(\nabla\Xi)^{-1}`$ and $`J=\det\nabla\Xi>0`$. Write $`\nabla U=e+[\varphi]`$. Here $`e`$ is the strain, $`\varphi`$ is the rotation vector, and $`[\varphi]v=\varphi\times v`$. Define the energy and the density

```math
Q(e,\varphi)=J\,\tilde W\big(\mathrm{sym}\,((e+[\varphi])M)\big),\qquad \rho=J\tilde\rho. \tag{8}
```

A change of variables shows that $`U=\tilde U\circ\Xi`$ solves the equations with (8) if and only if $`\tilde U`$ solves the equations of the virtual body at the same frequency. This is true for each frequency, also for zero, and it is known (Brun, Guenneau and Movchan 2009; Norris and Shuvalov 2011). The vector $`\partial Q/\partial\varphi`$ is the external torque per unit volume that this material needs. Let $`K`$ be the matrix in $`Q(0,\varphi)=\tfrac12\varphi\cdot K\varphi`$, and let $`k`$ be its largest eigenvalue. Both depend on the point.

**Lemma 5.** At a point of the cloak, $`\partial Q/\partial\varphi=0`$ for each $`e,\varphi`$ if and only if $`M`$ is a multiple of $`I`$.

*Proof.* If the derivative is always zero, then $`Q(0,\varphi)=0`$, so $`\mathrm{sym}(\Omega M)=0`$ for each skew $`\Omega`$. Lemma 1 gives $`M=pI`$. Conversely, $`\mathrm{sym}((e+[\varphi])pI)=pe`$ does not contain $`\varphi`$. ∎

**One map for each shape.** Call a cavity *enclosed* if it is inside a ball of radius $`a`$ and the body contains the concentric ball of a radius $`b>a`$. The cavity can have any shape. Each bounded cavity in an infinite solid is enclosed. A bounded body can have cavities that are not enclosed, for example a ring-shaped cavity in a ring. Put the centre of the balls at the origin, and let $`0<h<a`$. Put $`\Xi(X)=g(|X|)\,X/|X|`$, where $`g`$ is smooth with $`g'>0`$, $`g(r)=hr/a`$ for $`r\le a`$ and $`g(r)=r`$ for $`r\ge b`$. This map reduces the cavity by the factor $`h/a`$, which can be as small as necessary. It is smooth, its gradient is symmetric, and $`\nabla\Xi=I`$ on the outer boundary of the cloak. So the constructions below are possible for each enclosed cavity. They also apply to each other map with $`J>0`$.

### 5.1 Initial stress

**Theorem 5.** Let the physical body have an initial stress $`\sigma_0`$ that is in equilibrium without external forces and torques. The cavity can be free, or it can carry a pressure that stays normal to its surface. In the second case, "free of loads" in (a) and (b) means for the physical body that the surface carries only this pressure: for a displacement $`U`$, the traction per unit area of the reference surface changes by $`-p\,[(\mathrm{div}\,U)I-(\nabla U)^{\mathsf T}]n`$. Then assumption (a) is true for the physical body. Thus, if (a) is also true for the virtual body, and (b) and (c) are true, the cloaking map is the identity.

*Proof.* Use the stressed state as the reference state. The energy does not change in a rotation, so the stress obeys $`P(R)=R\sigma_0`$ for each rotation $`R`$. For $`U=t+\Omega X`$ the change of the stress is $`\Omega\sigma_0`$. Its divergence is $`\Omega\,\mathrm{div}\,\sigma_0=0`$. On a free cavity surface with normal $`n`$, the change of the traction is $`\Omega\sigma_0n=0`$. If a pressure $`p`$ acts, then $`\sigma_0n=-pn`$, and the change of the traction is $`-p\,\Omega n`$. This is equal to the change of the load, because $`\mathrm{div}\,U=0`$ and $`-\Omega^{\mathsf T}=\Omega`$. So the rigid motion is a static solution in the necessary sense. Theorem 4 gives the result. ∎

Parnell (2012) and Norris and Parnell (2012) make cloak materials with initial stress. There is no contradiction. The first paper treats antiplane motions only, and a rigid rotation is not such a motion in general. The designs of Norris and Parnell are for plane and antiplane motions; in three dimensions, their conditions permit no initial strain. Their cloak of finite thickness needs tractions on its inner and outer surfaces. Their second design is an infinite solid with a pressure in the hole. In both designs, the traction on the hole, per unit area of the reference surface, does not change during the motion. This is true for loads that keep their direction. Such loads apply a torque when the body turns, and (a) is false. If the pressure stays normal to the surface, (a) is true, and Theorem 5 shows that (b) is false.

### 5.2 Supports and external torque

**Theorem 6.**

1. For each enclosed cavity, a solid with the energy and density (8), in which a support supplies the torque $`\partial Q/\partial\varphi`$ at each point, is an exact cloak at each frequency and in statics.
2. The support applies no torque in every motion only at points where $`\nabla\Xi`$ is a multiple of $`I`$.
3. Let $`\tilde W`$ be isotropic with shear modulus $`\mu>0`$ and $`3\lambda+2\mu>0`$. Let three concentric balls have the radii $`h<a<R`$. The virtual hole is inside the first ball, the cavity contains the second ball, and the cloak is inside the third ball, which is inside the outer surface of the body. Hold the body in a rigid rotation by a unit small angle, around each of three perpendicular axes in turn. In a free solid this needs no energy. Here, the sum of the three stored energies, which external loads must supply, is at least

```math
\frac{5\pi}{6}\,\mu\,\frac{(a-h)^3(a+3h)}{R}. \tag{9}
```

*Proof.* Part 1 is the property of (8). Part 2 is Lemma 5. For part 3, let $`Y=\Xi^{-1}`$, $`M=\nabla Y=pI+N`$ and $`N=H+W`$ as in Proposition 1. Let $`\nu`$ be a unit vector, and let $`L`$ be a line in the direction $`\nu`$ at the distance $`r`$ from the centre, $`h<r<a`$. The part of $`L`$ in the ball of radius $`R`$ does not meet the virtual hole, and $`Y`$ is the identity at its two ends. So its image is a curve in the physical body, and this curve crosses the plane through the centre normal to $`\nu`$. The crossing point is not in the cavity, so its distance from the centre is at least $`a`$. The projection of the curve on this plane starts at distance $`r`$, reaches a distance of at least $`a`$, and returns. Its length is at least $`2(a-r)`$. The derivative of the projected curve is $`(I-\nu\nu^{\mathsf T})M\nu=(I-\nu\nu^{\mathsf T})N\nu`$. The part of $`L`$ has a length of at most $`2R`$, so the Cauchy–Schwarz inequality gives

```math
\int_L|(I-\nu\nu^{\mathsf T})N\nu|^2\ge\frac{2(a-r)^2}{R}.
```

Integrate over the lines with $`h<r<a`$. The integral over the ball of radius $`R`$ without the hole is at least

```math
\int_h^a 2\pi r\,\frac{2(a-r)^2}{R}\,dr=\frac{\pi(a-h)^3(a+3h)}{3R}.
```

The mean value of $`|(I-\nu\nu^{\mathsf T})N\nu|^2`$ over all directions $`\nu`$ is $`\tfrac15|H|^2+\tfrac13|W|^2`$. So the integral of this quantity has the same lower bound. By Proposition 1 without directors, the energy of the three rotations per unit volume of the virtual body is at least $`\mu(\tfrac32|H|^2+\tfrac56|W|^2)\ge\tfrac52\mu(\tfrac15|H|^2+\tfrac13|W|^2)`$. ∎

The bound (9) does not depend on the shape of the cavity or on the map. It does not become small when the virtual hole becomes small.

### 5.3 Selected frequencies

**Free solids with internal parts.** At each point the solid has internal motions $`z`$, for example rotations of small rotors. The stored energy per unit volume is a non-negative quadratic form $`a(y,z)`$ of $`y=(e,\varphi)`$ and $`z`$. The kinetic energy is that of $`\rho`$ and a quadratic form $`\tfrac12m(\dot z)`$ with $`m\ge0`$. The solid is *free* if for each rotation $`\varphi`$ there is a $`z=Z\varphi`$ with $`a((0,\varphi),Z\varphi)=0`$: the internal parts can turn with the body, and no external torque is necessary. At the squared frequency $`s`$, the elimination of $`z`$ gives the effective energy

```math
Q_s(y)=\underset{z}{\mathrm{stat}}\,\big[a(y,z)-\tfrac12 s\,m(z)\big].
```

**Lemma 6 (compound resonator).** Let $`0<s_1<\dots<s_N`$ and $`x\neq0`$. There are positive numbers $`m_1,\dots,m_N`$ and $`q_1,\dots,q_N`$ such that no $`q_j`$ is equal to an $`s_i`$ and

```math
\chi(s)=\sum_{j=1}^N\frac{s\,m_jq_j}{q_j-s}\quad\text{has the value }x\text{ at each }s_i. \tag{10}
```

*Proof.* Select $`q_j`$ that alternate with the $`s_i`$: $`s_1<q_1<s_2<\dots<s_N<q_N`$ if $`x>0`$, and $`0<q_1<s_1<q_2<\dots<q_N<s_N`$ if $`x<0`$. Put $`f(s)=\prod_i(1-s/s_i)\big/\prod_j(1-s/q_j)`$ and $`\chi=x(1-f)`$. Then $`\chi(s_i)=x`$ and $`\chi(0)=0`$. The poles of $`f`$ are simple, and $`f`$ is bounded for $`s\to\infty`$. Immediately to the left of $`q_j`$, the number of negative factors in $`f`$ is $`j+(j-1)`$ if $`x>0`$ and $`2(j-1)`$ if $`x<0`$. So $`-xf`$ goes to $`+\infty`$ there in both cases. The partial fractions with $`\chi(0)=0`$ are therefore $`\chi(s)=\sum_j\gamma_j\big(\tfrac1{q_j-s}-\tfrac1{q_j}\big)`$ with $`\gamma_j>0`$. Put $`m_j=\gamma_j/q_j^2`$. ∎

The function $`\chi`$ has a simple mechanical meaning. An internal part $`z`$ with inertia $`m`$ that is connected to a motion $`\zeta`$ by a spring of stiffness $`mq`$ has $`\mathrm{stat}_z[\tfrac12mq|z-\zeta|^2-\tfrac12sm|z|^2]=-\tfrac12\,\tfrac{smq}{q-s}|\zeta|^2`$. A set of $`N`$ such parts gives $`-\tfrac12\chi(s)|\zeta|^2`$.

**Theorem 7.**

1. *Each finite set of frequencies is possible.* Let $`0<s_1<\dots<s_N`$, and let $`W_0(e)`$ be the energy of any ordinary elastic solid, positive for $`e\ne0`$. For each enclosed cavity there is a free solid with internal parts, with non-negative energy and positive inertia, that has the static energy $`W_0`$ and is an exact cloak at each of the frequencies $`\omega_i=\sqrt{s_i}`$.
2. *No frequency band is possible for the wave field.* Let the two bodies be bounded, with given displacement on the outer surface, and with a free cavity and a free hole. In each of them, let the kinetic energy be positive for each motion that is not zero. Let the stored energy be a non-negative form on the motions with finite kinetic energy that is closed, also on the subspace of motions that are zero on the outer surface. Let a motion in this subspace that has zero energy have zero displacement. Let the physical body be free, let its rigid rotations with the turned internal parts have finite kinetic energy, and let $`I`$ be a band of $`s`$ in which both problems have a unique solution that depends continuously on the data (no point of $`I`$ is in the spectrum). If $`U_s=\tilde U_s\circ\Xi`$ in the cloak for each rigid rotation of the boundary and for infinitely many $`s`$ that have a limit point in $`I`$, then $`\Xi`$ is the identity.
3. *No frequency band is possible for the material.* Let a free solid have finitely many internal motions $`z`$ at each point, with $`a(0,z)+m(z)>0`$ if $`z\neq0`$. If at each point of the cloak $`Q_s=Q`$ for infinitely many $`s`$, then $`\Xi`$ is the identity.
4. *An exact wave field needs internal resonance, and it is possible at only finitely many frequencies.* Let a free solid have finitely many internal motions $`z`$ at each point, with $`a(0,z)+m(z)>0`$ if $`z\neq0`$, and with $`a`$ and $`m`$ measurable in $`X`$. Let it be in the setting of Lemma 7 below, and let $`\Xi`$ be different from the identity.
   - If the cloak is exact at $`s_1`$, then $`Q_s(0,\cdot)`$ has a pole in the interval $`0<s<s_1`$ at each point of a set of positive volume in the cloak.
   - If the cloak is exact at $`s_1`$ and at $`s_2>s_1`$, then the same is true for the interval $`s_1<s<s_2`$.
   - Let the outer boundary of the cloak also be Lipschitz, and let $`\Xi`$ be $`C^1`$ up to it. Then the cloak is exact at only finitely many values of $`s`$.

*Proof of part 1.* At each point, $`Q(y)-W_0(e)`$ is a quadratic form of the nine components of $`y`$. Its positive and negative parts give matrices $`L_+,L_-`$ with $`Q(y)-W_0(e)=\tfrac12|L_+y|^2-\tfrac12|L_-y|^2`$. Connect one family of compound resonators to the motion $`\zeta=L_+y`$, with $`\chi_+(s_i)=-1`$, and one to $`\zeta=L_-y`$, with $`\chi_-(s_i)=1`$. Lemma 6 gives both. The effective energy is

```math
Q_s(y)=W_0(e)-\tfrac12\chi_+(s)|L_+y|^2-\tfrac12\chi_-(s)|L_-y|^2 ,
```

so $`Q_{s_i}=Q`$ and $`Q_0=W_0`$. The internal parts can follow each rotation with $`z=\zeta`$ and zero energy, so the solid is free. By (8), $`U`$ is a motion of this solid at the frequency $`\omega_i`$ if and only if its image is a motion of the virtual body.

*Proof of part 2.* Let $`\mathcal A\ge0`$ be the self-adjoint operator of the energy, relative to the kinetic energy, for motions that are zero on the outer surface. Take the boundary displacement $`\omega\times X`$. The physical body is free, so $`u_0=\omega\times X`$, with the internal parts turned, has zero energy and is a static solution. The solution at $`s`$ is $`u_s=u_0+s(\mathcal A-s)^{-1}u_0`$. It is analytic in $`s`$ outside the spectrum, which is a closed subset of $`[0,\infty)`$. The complement of the spectrum is connected and contains $`I`$ and the negative numbers. The same is true for the virtual body with $`\omega\times x`$. The equality at infinitely many points with a limit point in $`I`$ thus continues to each $`s<0`$. For $`s\to0`$ through negative numbers, $`s(\mathcal A-s)^{-1}u_0`$ converges to a motion with zero energy that is zero on the outer surface, up to the sign. Its displacement is zero. The limit of the equality is $`\omega\times X=\omega\times\Xi(X)`$ for each $`\omega`$, so $`\Xi(X)=X`$.

*Proof of part 3.* Write $`a(y,z)-\tfrac12sm(z)`$ with the matrix $`A-sB`$ for $`z`$, where $`A,B\ge0`$ and $`A+B>0`$. The two matrices can be diagonalized together. Because $`a\ge0`$, the coupling of $`y`$ and $`z`$ is zero for each $`z`$ with $`Az=0`$. So $`Q_s(y)`$ is a rational function of $`s`$ that is regular at $`s=0`$, and $`Q_0(y)`$ is the least value of $`a(y,z)`$ over $`z`$. The rational function $`Q_s(0,\varphi)`$ has the value $`Q(0,\varphi)`$ infinitely many times, so it is constant. The solid is free, so $`Q(0,\varphi)=Q_0(0,\varphi)=0`$. Then $`M`$ is a multiple of $`I`$ at each point, as in the proof of Lemma 5, and Lemma 2 gives the result. ∎

**Setting of Lemma 7.** The bodies are bounded and have Lipschitz boundaries. The virtual body is connected and uniform, with $`\tilde W(E)>0`$ for $`E\neq0`$. The cloak does not touch the outer surface $`\Gamma`$ of the body. Outside the cloak, $`\Xi`$ is the identity and the two bodies have the same material. The map $`\Xi`$ and its inverse are Lipschitz, and in the cloak $`\Xi`$ is $`C^1`$ with $`J>0`$. The physical body has a positive density $`\rho`$ and an effective energy $`Q_s`$, a quadratic form of $`\nabla U`$ at each point. Both are measurable and bounded, but they can be discontinuous, and $`Q_s`$ can be negative. The cloak is *exact at* $`s>0`$ if, for each solution $`\tilde U`$ in $`H^1`$ at the squared frequency $`s`$ in the virtual body with a free hole, the image $`U=\tilde U\circ\Xi`$ is a solution in the physical body with a free cavity. The displacement on $`\Gamma`$ is not restricted.

**Lemma 7 (energy at an exact frequency).** If the cloak is exact at $`s`$, then $`\rho=J\tilde\rho`$, and for each displacement field $`U`$ in $`H^1(B)`$

```math
\int_B Q_s(U)\,dX=\int_B Q(U)\,dX. \tag{11}
```

Here $`Q`$ is the energy (8) of the ideal cloak in the cloak, and the energy of the virtual body outside the cloak. The field $`U`$ does not have to be a solution. The two energies can be different at a point, but their totals are equal.

*Proof.* Use the coordinates of the virtual body, and write $`u=U\circ\Xi^{-1}`$. The ideal cloak becomes the virtual body with constant coefficients $`\tilde C_{ijkl}`$ and $`\tilde\rho`$. The physical body gets the bounded coefficients $`\hat C_{ijkl}=\hat C_{klij}`$ and $`\hat\rho=\rho/J`$, where the energy is $`\tfrac12\hat C_{ijkl}u_{i,j}u_{k,l}`$. Let $`\mathcal U`$ be the set of all solutions $`u`$ in the virtual body with a free hole, without a condition on $`\Gamma`$. Each $`u`$ in $`\mathcal U`$ is analytic in the interior and is a solution for both sets of coefficients.

*Step A: there are sufficient solutions.* (i) At each interior point, the values of $`(u,\nabla u,\nabla^2u)`$ for $`u`$ in $`\mathcal U`$ fill the full space $`\mathcal E`$ that the equation $`\tilde C_{ijkl}u_{k,jl}+s\tilde\rho u_i=0`$ permits. (ii) The displacements of the fields in $`\mathcal U`$ on the surface of the hole are dense in $`H^{1/2}`$.

Let $`h`$ be a force in a small closed ball $`B_0`$, and let $`g`$ be a traction on the hole. Let the work $`\int h\cdot u+\langle g,u\rangle`$ be zero for each $`u`$ in $`\mathcal U`$. Let $`e_1,\dots,e_r`$ be a basis of the eigenfields at $`s`$, which are the solutions in $`\mathcal U`$ with zero displacement on $`\Gamma`$. Usually there are none, and $`r=0`$. The loads have zero work on them, so by the Fredholm alternative there is a field $`w`$ in the virtual body with these loads and $`w=0`$ on $`\Gamma`$. By reciprocity, the traction of $`w`$ on $`\Gamma`$ has zero work on the displacement of each $`u`$ in $`\mathcal U`$. These displacements are all those on which the tractions of $`e_1,\dots,e_r`$ have zero work. So the traction of $`w`$ is a combination of the tractions of $`e_1,\dots,e_r`$. Subtract the same combination of the fields $`e_1,\dots,e_r`$ from $`w`$. Then the loads are the same, and the displacement and the traction of $`w`$ on $`\Gamma`$ are zero. So the extension of $`w`$ by zero across $`\Gamma`$ is a solution near $`\Gamma`$. Solutions are analytic, and the virtual body without $`B_0`$ is connected, so $`w=0`$ outside $`B_0`$. For $`h=0`$ this gives $`w=0`$ and $`g=0`$, which is (ii). For $`g=0`$, reciprocity in $`B_0`$ shows that $`h`$ has zero work on each solution that is defined near $`B_0`$. So $`\mathcal U`$ is dense in these local solutions, in $`L^2(B_0)`$, and by interior estimates also with all derivatives at the centre. Local solutions with each value in $`\mathcal E`$ exist by the Cauchy–Kovalevskaya theorem: the displacement and its normal derivative on a plane can be selected, and the equation gives the second normal derivative. The values for $`\mathcal U`$ are a linear space of finite dimension that is dense in $`\mathcal E`$, so they are equal to $`\mathcal E`$. This is (i).

*Step B: the coefficients.* For $`u`$ in $`\mathcal U`$, $`(\partial_j\hat C_{ijkl})u_{k,l}+\hat C_{ijkl}u_{k,jl}+s\hat\rho u_i=0`$, where the derivative of $`\hat C`$ is a distribution. By (i), near each point there are solutions in $`\mathcal U`$ whose values are a basis of $`\mathcal E`$. So this linear form is zero on $`\mathcal E`$, and it is a combination of the three equations that define $`\mathcal E`$. The coefficients of $`u`$ show that the combination is the multiplication by $`c=\hat\rho/\tilde\rho`$. The coefficients of $`\nabla^2u`$ and $`\nabla u`$ give, for $`D=\hat C-c\,\tilde C`$,

```math
D_{ijkl}=-D_{ilkj},\qquad \partial_j\hat C_{ijkl}=0,\qquad\text{so}\quad \partial_jD_{ijkl}=-(\partial_jc)\,\tilde C_{ijkl}.
```

Because $`D_{ijkl}=D_{klij}`$, also $`D_{ijkl}=-D_{kjil}`$. So $`(\partial_jc)(\tilde C_{ijkl}+\tilde C_{kjil})=0`$. The constant linear map $`v\mapsto v_j(\tilde C_{ijkl}+\tilde C_{kjil})`$ is one-to-one, because its product with $`v_lp_ip_k`$ is $`2\tilde C_{ijkl}p_iv_jp_kv_l>0`$ for $`v,p\neq0`$. So $`\nabla c=0`$, and $`c`$ is constant. Outside the cloak $`c=1`$. Thus $`\rho=J\tilde\rho`$, $`D=\hat C-\tilde C`$ is zero outside the cloak, and $`\partial_jD_{ijkl}=0`$.

*Step C: the total energy.* Put $`b(v,u)=\int D_{ijkl}v_{i,j}u_{k,l}\,dx`$. If $`v`$ is smooth and zero near the boundary, and $`u`$ is smooth, integration by parts gives $`b(v,u)=0`$, because $`\partial_jD_{ijkl}=0`$ and $`D_{ijkl}u_{k,jl}=0`$. By continuity, $`b(v,u)=0`$ for each $`u`$ in $`H^1`$ and each $`v`$ in $`H^1_0`$. So $`b`$ depends only on the boundary values of $`v`$ and $`u`$, and only on those on the hole, because $`D=0`$ near $`\Gamma`$. If $`u`$ is in $`\mathcal U`$, the difference of the weak equations of the two bodies gives $`b(v,u)=0`$ for each $`v`$ in $`H^1`$ that is zero on $`\Gamma`$. Because $`D=0`$ near $`\Gamma`$, this is also true for each other $`v`$ in $`H^1`$. By (ii) and continuity, $`b=0`$. This is (11). ∎

*Proof of Theorem 7, part 4.* Let $`\omega`$ be a rotation vector and use the rigid field $`U=\omega\times X`$ in (11). Because $`Q\ge0`$ in the cloak and a rigid rotation has no energy outside the cloak,

```math
\int_C Q_s(0,\omega)\,dX=\int_C Q(0,\omega)\,dX\ \ge 0\qquad\text{at each exact } s.
```

The right side does not depend on $`s`$. The solid is free, so as in the proof of part 3, at each point

```math
Q_s(0,\omega)=-\sum_i\frac{s\,b_i\beta_i^2}{a_i(a_i-sb_i)},\qquad a_i>0,\ b_i\ge0. \tag{12}
```

Here $`a_i`$ and $`b_i`$ are the diagonal values of $`A`$ and $`B`$, and $`2\beta_iz_i`$ are the terms of $`a((0,\omega),z)`$ that are linear in $`z`$. For $`a_i=0`$ this coupling is zero, and there is no term in the sum. The function (12) is zero at $`s=0`$, and it decreases between two poles. It decreases strictly unless it is zero for all $`s`$.

*One frequency.* If the first statement is false for $`s_1`$, then for each $`\omega`$ the function (12) has no pole in $`0<s\le s_1`$ at almost every point ($`s_1`$ is not a pole because $`Q_{s_1}`$ is bounded). So $`Q_{s_1}(0,\omega)\le0`$ almost everywhere, and the integral of $`Q(0,\omega)\ge0`$ is zero. Thus $`Q(0,\omega)=0`$ in the cloak for each $`\omega`$. Then $`M`$ is a multiple of $`I`$ at each point, as in the proof of Lemma 5, and $`\Xi`$ is the identity by Lemma 2.

*Two frequencies.* If the second statement is false, then (12) has no pole in $`s_1\le s\le s_2`$ at almost every point, and $`Q_{s_2}(0,\omega)\le Q_{s_1}(0,\omega)`$. The integrals are equal, so the two functions are equal almost everywhere, and (12) is zero for all $`s`$. Again the integral of $`Q(0,\omega)`$ is zero, and $`\Xi`$ is the identity.

*Infinitely many frequencies.* Let the cloak be exact at infinitely many $`s`$, and select a countable infinite set of them. By step B, $`D_{ijkl}=-D_{ilkj}`$, so the energy of $`D`$ is zero for each gradient of rank one. Thus, at almost every point, for all vectors $`a,b`$ and all selected $`s`$, $`Q_s(a\otimes b)=c\,Q(a\otimes b)`$, where $`c>0`$ does not depend on $`s`$. (Here $`c=1`$, but this is not necessary.) The left side is a rational function of $`s`$ that is regular at $`s=0`$, and it has the same value infinitely many times. So it is constant, and $`Q_0(a\otimes b)=c\,Q(a\otimes b)`$. The solid is free and $`Q_0\ge0`$, so $`Q_0`$ depends only on the strain. The gradients $`a\otimes b`$ and $`b\otimes a`$ have the same strain. Therefore $`Q(a\otimes b)=Q(b\otimes a)`$ at almost every point, and by continuity at each point of the cloak.

Put $`N=M^{\mathsf T}`$ and $`f(a,b)=2\tilde W(\mathrm{sym}(a\otimes b))`$. Then $`f(a,b)=f(b,a)`$, $`f(a,b)>0`$ for $`a,b\neq0`$, and (8) gives

```math
f(a,Nb)=f(Na,b)\qquad\text{for all } a,b.
```

The matrix $`N`$ has a real eigenvector $`a`$ with $`Na=\lambda a`$. Thus $`f(a,Nb)=\lambda^2f(a,b)`$ for each $`b`$. The quadratic form $`f(a,\cdot)`$ is positive, so it is the square of a norm with a scalar product, and $`N`$ is $`p=|\lambda|`$ times an orthogonal matrix for this scalar product. Because $`\det N>0`$, the matrix $`N/p`$ is diagonalizable over the complex numbers with the eigenvalues $`1,\kappa,\bar\kappa`$ and $`|\kappa|=1`$. Let $`Nv=p\kappa v`$ with $`v=v_1+iv_2\neq0`$. The identity for $`f`$ is polynomial, so it is also true for complex vectors. For $`a=v`$ and $`b=\bar v`$ it gives $`\bar\kappa^2f(v,\bar v)=\kappa^2f(v,\bar v)`$. The matrix $`\mathrm{sym}(v\otimes\bar v)=v_1\otimes v_1+v_2\otimes v_2`$ is real and not zero, so $`f(v,\bar v)>0`$ and $`\kappa^2`$ is real. Thus $`\kappa`$ is $`1`$, $`-1`$ or $`\pm i`$, and the trace of $`N/p`$ is $`3`$, $`-1`$ or $`1`$. This trace is continuous and the cloak is connected, so it has the same value at all points, also at the outer boundary of the cloak. A Lipschitz surface has a tangent plane at almost every point. At such a point of the outer boundary, $`\nabla\Xi\,t=t`$ for two independent tangent vectors $`t`$, because $`\Xi`$ is the identity on the surface. So $`1`$ is an eigenvalue of $`N`$ with multiplicity two or three. This is possible only for $`\kappa=1`$. Then $`N=pI`$ at each point of the cloak, and $`\Xi`$ is the identity by Lemma 2. ∎

**Remarks on part 4.** Parts 1 and 4 together give a sharp result: each finite set of nonzero frequencies is possible, and no infinite set is possible. Part 4 does not include internal masses that are connected to the displacement, energies that contain the gradient of $`z`$, damping, gyroscopes or active parts.

*Resonances that depend on the position.* In the setting of Lemma 7, $`Q_s`$ is bounded in the full body. This excludes a solid whose local resonances change continuously from point to point and fill a band. The third statement of part 4 is also true for such solids, because its proof is local. It is sufficient that almost every point of the cloak has, for infinitely many $`s`$, a neighbourhood in which $`Q_s`$ is bounded and the image fields satisfy the weak equations for all test fields that are zero outside this neighbourhood. Then $`\Xi`$ is the identity. The neighbourhood can depend on $`s`$. Here $`c=\rho/(J\tilde\rho)`$ does not have to be 1, but it is positive and does not depend on $`s`$, which is sufficient. If $`a`$ and $`m`$ are continuous in $`X`$, each point has a neighbourhood with a bounded $`Q_s`$ for all but finitely many $`s`$.

The proof needs only countably many $`s`$. For each ball with a rational centre and a rational radius, consider the $`s`$ for which the ball is in such a neighbourhood. Select all of them if their number is finite, and a countable infinite set of them if it is not. Then almost every point still has infinitely many of the selected $`s`$.

*Comparison with part 2.* Part 2 uses only rigid rotations of the boundary, but its condition on zero energy is not true for all free solids: the solids of Theorem 8 with a radial map have twists with zero static energy. Parts 3 and 4 do not have this condition. Part 4 uses all solutions of the virtual body, as the definition of a cloak requires. The plane example in the figure is consistent with part 4. For the rotors for frequency 4, $`Q_s(0,\cdot)`$ has a pole at the frequency 3.48. For the rotors for frequencies 3 and 5, it has poles at 2.63 and 4.66.

Part 1 is an existence result for a continuum model. It does not give a microstructure. The use of rotational resonance for a cloak near one frequency is due to Nassar, Chen and Huang (2020).

### 5.4 Frequency bands and approximate cloaks

A band is not possible exactly, but it is possible approximately. The cost is rotational inertia. A *free solid with rotors* has one rotor at each point, with the rotation vector $`\theta`$, the inertia $`j`$ per unit volume, and a stored energy $`V(e,\varphi-\theta)\ge0`$.

**Theorem 8.** Let $`0<s_1<s_2`$ and $`0<\varepsilon<1`$.

1. *Sufficient.* If at each point

```math
j\ \ge\ \frac{k\,(1-\varepsilon^2)}{2\varepsilon}\Big(\frac1{s_1}-\frac1{s_2}\Big), \tag{13}
```

there is a free solid with rotors with $`(1-\varepsilon)Q\le Q_s\le(1+\varepsilon)Q`$ for each $`s`$ in $`[s_1,s_2]`$.

2. *Necessary, for each design of this type.* Take any free solid with finitely many internal motions $`z`$ at a point, with $`a(0,z)+m(z)>0`$ if $`z\neq0`$. Let $`v`$ be a unit vector with $`Kv=kv`$ and $`k>0`$. Let $`j_v`$ be the least value of $`m(z)`$ for all $`z`$ with $`a((0,v),z)=0`$. This is the moment of inertia of the internal parts, per unit volume, in a slow rigid rotation around $`v`$. If $`(1-\varepsilon)Q(0,v)\le Q_s(0,v)\le(1+\varepsilon)Q(0,v)`$ for each $`s`$ in $`[s_1,s_2]`$, then (13) is true with $`j_v`$ in place of $`j`$.

3. *Error of the wave field.* Let the bodies be bounded, with given displacement on the outer surface, and let the virtual body be connected with a Lipschitz boundary. Let the physical body have a free cavity, the density $`\rho`$ of (8) in the cloak, and the same material as the virtual body outside the cloak. There, $`Q`$ is the energy of the virtual body. Let $`\lambda_1,\lambda_2,\dots`$ be the squared eigenfrequencies of the virtual body with zero displacement on the outer surface and a free hole. Let $`s`$ be in $`[s_1,s_2]`$ and $`d=\inf_n|1-s/\lambda_n|`$. If $`(1-\varepsilon)Q\le Q_s\le(1+\varepsilon)Q`$ at almost every point with $`\varepsilon<d`$, then the physical body has exactly one field, and the difference between this field and the field of the ideal cloak with the same boundary displacement, in the norm of the energy $`Q`$, is at most $`\varepsilon/(d-\varepsilon)`$ times the norm of the ideal field.

*Proof of part 1.* If $`k=0`$, then $`Q`$ does not depend on $`\varphi`$, and $`V=Q`$ is sufficient. Let $`k>0`$. Select $`x>0`$ with $`\tfrac1x=\tfrac1{js_2}+\tfrac{\varepsilon}{k(1-\varepsilon)}`$ and put $`V(e,\psi)=\min_t[Q(e,\psi+t)+\tfrac12x|t|^2]\ge0`$. Then $`Q_s(e,\varphi)`$ is the stationary value of $`Q(e,\varphi-\theta+t)+\tfrac12x|t|^2-\tfrac12js|\theta|^2`$ for $`t`$ and $`\theta`$. Put $`\tau=t-\theta`$, and eliminate $`\theta`$ for a constant $`\tau`$. The result is

```math
Q_s(e,\varphi)=\underset{\tau}{\mathrm{stat}}\,\big[Q(e,\varphi+\tau)+\tfrac12q|\tau|^2\big]=Q-\tfrac12\,\beta\cdot(K+qI)^{-1}\beta,\qquad \frac1q=\frac1x-\frac1{js},\quad \beta=\frac{\partial Q}{\partial\varphi}.
```

If $`js=x`$, then $`\tau=0`$ and $`Q_s=Q`$. Because $`Q\ge0`$ is quadratic, $`\beta`$ is in the range of $`K`$ and $`Q\ge\tfrac12\beta\cdot K^{-1}\beta`$ with the inverse on this range. Therefore $`0\le Q-Q_s\le\tfrac{k}{k+q}Q`$ if $`q>0`$, and $`0\le Q_s-Q\le\tfrac{k}{|q|-k}Q`$ if $`q<-k`$. On the band, $`\tfrac1q`$ increases with $`s`$. At $`s_2`$ it is $`\tfrac{\varepsilon}{k(1-\varepsilon)}`$, and at $`s_1`$ it is at least $`\tfrac{\varepsilon}{k(1-\varepsilon)}-\tfrac{2\varepsilon}{k(1-\varepsilon^2)}=-\tfrac{\varepsilon}{k(1+\varepsilon)}`$ by (13). So $`k+q\ge k/\varepsilon`$ if $`q>0`$, and $`|q|-k\ge k/\varepsilon`$ if $`q<0`$. Both fractions are at most $`\varepsilon`$.

*Proof of part 2.* Put $`f(s)=2Q_s(0,v)`$. Diagonalize as in the proof of Theorem 7, part 3. This gives $`f(s)=\alpha-\sum_i\beta_i^2/(a_i-sb_i)`$ with constants $`\beta_i`$, $`a_i>0`$ and $`b_i\ge0`$. The solid is free, so $`f(0)=0`$, and $`f'(0)=-\sum_ib_i\beta_i^2/a_i^2=-j_v`$. The function $`-f`$ is rational, and its imaginary part is not negative if the imaginary part of $`s`$ is positive. The same is true for $`1/f=-1/(-f)`$. If $`j_v=0`$, then $`f`$ is constant and thus zero, which is not possible because $`k>0`$. So $`j_v>0`$, and the partial fractions of $`1/f`$ are

```math
\frac1{f(s)}=-\frac1{j_v\,s}+c_0+c_1s+\sum_i\frac{\gamma_i}{p_i-s},\qquad c_1\ge0,\ \gamma_i>0 .
```

The poles are the zeros of $`f`$, and none is in the band. So the derivative of $`1/f`$ on the band is at least $`1/(j_vs^2)`$, and

```math
\frac1{j_v}\Big(\frac1{s_1}-\frac1{s_2}\Big)\le\frac1{f(s_2)}-\frac1{f(s_1)}\le\frac1k\Big(\frac1{1-\varepsilon}-\frac1{1+\varepsilon}\Big)=\frac{2\varepsilon}{k(1-\varepsilon^2)} .
```

*Proof of part 3.* On the motions that are zero on the outer surface, use the energy of the ideal cloak as the scalar product. The equations of the ideal cloak have the operator $`I-s\mathcal K`$, where $`\mathcal K`$ is compact (by the Korn inequality) and self-adjoint with the eigenvalues $`1/\lambda_n`$. Its inverse has the norm $`1/d`$. The change of the material adds an operator with a norm of at most $`\varepsilon`$, and a load with a norm of at most $`\varepsilon`$ times that of the ideal field. ∎

The same number (13) is sufficient and necessary, so the law for the inertia is sharp. It has three consequences.

* For an error of zero, the inertia is infinite. No free solid of this type has the ideal effective energy in a band at a point with $`k>0`$.
* For $`s_1\to0`$, the inertia is infinite. At a point with $`k>0`$, $`Q_s(0,v)\le0`$ below the first resonance, so the material is never similar to the ideal cloak near zero frequency. This agrees with Theorem 4 for statics.
* For each other band and each $`\varepsilon`$, a finite inertia is sufficient in this continuum model. Rotors with a very large inertia almost do not turn, and they replace the support of Theorem 6.

The model does not connect $`j`$ with $`\rho`$, but a microstructure does. If the rotors are in cells of radius $`r`$ and their mass is part of $`\rho`$, then $`j\le\rho r^2`$, and (13) gives a lower limit for the size of the cells.

A compound rotor can replace the simple rotor. Then $`js`$ becomes $`\chi(s)+m_0s`$ with $`\chi`$ as in (10) and an inertia $`m_0\ge0`$ that is rigidly connected. The solid is an exact cloak at each frequency for which $`\chi(s)+m_0s=x`$ at each point with $`k>0`$. Near a resonance $`\chi`$ is large, so a very small inertia is sufficient for one frequency, but not for a band.

In statics, the energy of the solid in part 1 is the least value of $`Q`$ over $`\varphi`$. It is zero for some strains $`e\neq0`$ at each point where $`M`$ is not a multiple of $`I`$. This has no effect on the band $`[s_1,s_2]`$. Below the band the material can be unsuitable for waves: for $`0<js<kx/(k+x)`$ the number $`q`$ is between $`-k`$ and zero. For $`js`$ immediately below this limit, the smallest value of $`Q_s`$ for unit gradients of rank one is negative, and it goes to $`-\infty`$ at the limit. So the effective energy is not strongly elliptic for these $`s`$. Part 2 does not include damping, gyroscopes, active parts, or a coupling between internal motions of different points. Cassier and Milton (2017) use functions of the same type for bounds on the cloaking of electromagnetic fields.

### 5.5 Backgrounds with strains that cost no energy

**Theorem 9.** Let $`\tilde W\ge0`$, and let $`\mathcal N`$ be the space of strains with $`\tilde W=0`$.

1. The ideal cloak (8) needs no external torque if and only if $`\mathrm{sym}(\Omega M)\in\mathcal N`$ for each skew $`\Omega`$, at each point. In this case it is an ordinary elastic solid.
2. For an ideal compressible fluid, $`\tilde W(E)=\tfrac12\kappa(\mathrm{tr}\,E)^2`$, the condition is $`M^{\mathsf T}=M`$. For each enclosed cavity there is an exact free cloak at all frequencies.

*Proof.* The torque $`\partial Q/\partial\varphi`$ is always zero if and only if $`Q(0,\varphi)=0`$ for each $`\varphi`$, because $`Q\ge0`$ is quadratic. This is the condition in part 1, and then $`Q`$ depends only on $`e`$. For the fluid, $`\mathcal N`$ is the space of traceless strains, and $`\mathrm{tr}(\Omega M)=0`$ for each skew $`\Omega`$ if and only if $`M`$ is symmetric. The map at the start of this section has a symmetric gradient and applies to each enclosed cavity. ∎

The material in part 2 is the pentamode cloak of Norris (2008). For $`\mathcal N=\{0\}`$, Lemma 1 gives again $`M=pI`$. Strains without energy are not sufficient for an exception. For example, let $`\mu>0`$ and $`3\lambda+2\mu=0`$. The static equations are elliptic, (c) is true by Lemma 4, and Theorem 4 gives the identity. For isotropic Cosserat solids, Theorem 2 gives the complete list of the exceptions.
