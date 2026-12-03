# Exact restricted visibility of the Flagged Tetrahedron

Let \(F\) denote the flag ray and let \(\psi_1,\ldots,\psi_4\) be the four tetrahedral rays in the plane \(F^\perp\). Put \(r=1-\sqrt{2/3}\). Under the atlas library conventions, the pair library, the joined polar and pair library, and the joined zero-bias library all have visibility
\[
v_* = 1-\frac{3r}{2(1+r)} \simeq 0.7674234614.
\]
The optimizer below has zero tangent bias at the flag and at each tetrahedral label.

## Bases and symmetries

Every basis in the pair library consists of \(F\) and two orthogonal vectors in \(F^\perp\). There are two types.

- A pair of tetrahedral rays produces the eigenbasis of \(P_i-P_j\) on the plane. If \(\mathbf n_i,\mathbf n_j\) are their unit Bloch vectors, the two basis vectors have Bloch directions \(\pm(\mathbf n_i-\mathbf n_j)/\|\mathbf n_i-\mathbf n_j\|\). Their best tetrahedral squared fidelities are both \((1+\sqrt{2/3})/2\), attained at \(i\) and \(j\), respectively. The other two tetrahedral Bloch vectors are orthogonal to \(\mathbf n_i-\mathbf n_j\), giving fidelity \(1/2\). If both plane columns receive tetrahedral labels, their combined in-plane leakage is at least \(r\), with equality at the respective best labels.
- A flag and tetrahedral pair produces the plane basis \((\psi_i,\psi_i^\perp)\). The first vector has best fidelity \(1\). The second has best fidelity \(2/3\), since the overlap squared between distinct tetrahedral rays is \(1/3\). If both plane columns receive tetrahedral labels, the combined in-plane leakage is at least \(1/3>r\).

The nonsingular polar triples consist of the flag and two tetrahedral rays. Their plane basis is the first type above. To see this, fix the phases of the two rays to make their mutual inner product positive. In a suitable plane basis the columns are \((\cos\theta,\sin\theta)^T\) and \((\sin\theta,\cos\theta)^T\) with \(0<\theta<\pi/4\). Their column matrix is positive definite, so its unitary polar factor is the identity. In the same coordinates \(P_i-P_j\) is diagonal with entries \(\cos 2\theta,-\cos 2\theta\). The omitted polar triples lie wholly in the plane.

Tetrahedral rotations permute the tetrahedral rays and both types of basis. Extend each qubit rotation by the identity on \(F\), and average over the rotations while permuting labels accordingly. The library and the leakage constraints are invariant under this operation. For a tetrahedral label, the tangent plane is spanned by \(F\) and the ray's perpendicular within \(F^\perp\). Every library column lies on the flag axis or in the tetrahedral plane, so the tangent effect at such a label is diagonal in those two directions. Averaging makes corresponding diagonal entries equal across the four labels. At the flag label, averaging makes the tangent effect scalar because the tetrahedral rotations fix no nonzero vector in qubit Bloch space.

## Optimality bound

For a mixture of library bases with arbitrary labels, write \(x\) for the mass of the flag label and \(y\) for the mass of plane columns assigned to it. Let \(z\) be the flag-axis mass assigned to tetrahedral labels and \(w\) the total in-plane leakage of plane columns assigned to tetrahedral labels. Each basis has one flag-axis column, so
\[
z=1-x+y.
\]
For each basis assignment with both plane columns sent to tetrahedral labels, the bounds above give \(w\ge r\). If a plane column is sent to the flag label, that basis contributes at least one unit to \(y\) and has nonnegative \(w\). Thus linearity gives \(w+r y\ge r\) for all mixtures.

After averaging, the flag's tangent eigenvalues are both \(y/2\). At each tetrahedral label they are \(z/4,w/4\), and the label mass is \((3-x)/4\). With \(\tau=(1-v)/3\), feasibility requires
\[
y \le 2\tau x,\qquad
z,w \le \tau(3-x).
\]
Combining these inequalities yields
\[
r \le w+r y
  \le \tau(3-x)+r\min\{2\tau x,(1-\tau)x+3\tau-1\}.
\]
For \(0\le\tau<r/[2(1+r)]\), the two affine terms in the minimum cross at \(x=1\). The displayed upper bound has positive slope \(r(1-\tau)-\tau\) below \(1\) and nonpositive slope \((2r-1)\tau\) above \(1\). Its maximum is therefore \(2\tau(1+r)<r\), a contradiction. This proves the upper bound for the joined library, hence also for its pair and zero-bias restrictions.

## Zero-bias optimizer

Set \(p=r/(1+r)\). Use a basis of the first type with probability \(1-p\) and assign both plane columns to their best tetrahedral labels. Use a basis of the second type with probability \(p\) and assign the exact ray to its own tetrahedral label and its plane perpendicular to the flag label. Independently assign the flag-axis column to a tetrahedral label with probability \(p\), and to the flag label otherwise. Average the resulting labelled bases over the tetrahedral rotations.

The construction gives \(y=p\), \(z=p\), and \(w=(1-p)r=p\), hence \(x=1\). The flag tangent effect is \((p/2)I_2\) at mass \(1\). Each tetrahedral tangent effect is \((p/4)I_2\) at mass \(1/2\). All tangent biases vanish, and all five labels have leakage ratio \(p/2=r/[2(1+r)]\). Both basis types belong to the pair library, proving attainment for all three stated visibilities.

## Polar-only rungs

With intended labels, only the first type is available and assigns the flag-axis column to the flag and both plane columns to their intended tetrahedral labels. The averaged masses have \(x=1\), \(y=z=0\), and \(w=r\). This gives visibility \(1-3r/2\simeq0.7247448714\).

With relabelling, the first type satisfies \(w+(r/2)y\ge r\) because each plane column sent to a tetrahedral label contributes at least \(r/2\). Replacing the coefficient \(r\) on \(y\) in the preceding bound by \(r/2\) gives \(r\le \tau(2+r)\). Indeed, for \(\tau< r/(2+r)\) the resulting affine upper bound is maximized at \(x=1\). This lower bound on \(\tau\) is attained using the first type with both plane columns tetrahedrally labelled, sending the flag-axis column to a tetrahedral label with probability \(r\), and averaging. Then \(x=1-r\), \(y=0\), and \(z=w=r\). The resulting polar-only relabelled visibility is \(1-3r/(2+r)\simeq0.7478775383\).

At the nine-label geodesic endpoint each tetrahedral ray occurs twice. The same values hold there. Merging duplicate labels adds their tangent inequalities, and splitting a label in fixed proportions preserves each inequality and zero bias by homogeneity. The library omits coincident pairs and singular triples, so the bases available after identifying duplicates are the same two types.
