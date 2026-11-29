# Physics #1 extension: minimum phase measurements in a finite-dimensional network

This is a classification of a broader ideal linear phase model and a sharp design count, not an assertion about arbitrary unknown instrumental effects or a real dark-matter network.

## General finite-dimensional phase model

Let x belong to a compact domain D in R^p with nonempty interior. Suppose the angular data, with axes already calibrated, are

    y = A x + C θ modulo 2π.

Here each component of θ is a freely unknown phase, A is real, and C is an integer matrix (integer coefficients are required for arithmetic on phase variables). Different rows may represent different sensors, spectral lines or epochs. Shared or independent phases, referenced channels, and known geometry changes are encoded in A,C. Unknown phase terms outside this model need not be removable.

Take any integral basis of the integer left kernel of C as the rows of K. Then the exact observed equivalence relation is

    x ~ x'  iff  B(x−x') ∈ 2π Z^k,   B=K A.

Proof. The torus image of C is a compact subtorus. An integer character annihilates that image exactly when its row lies in the integer left kernel. That image is precisely the common kernel of these characters: use Smith normal form U C V=diag(d_1,…,d_r,0), with U,V unimodular. Each nonzero integer d_i acts surjectively on the circle, so only the last transformed coordinates constrain membership. The membership test for A(x−x') is exactly the displayed condition. This proves both necessity and sufficiency, not merely cancellation of selected nuisance phases.

## Sharp observation count with freely designed calibrated linear phases

Let W=D−D, N=ker(B), r=rank(B), and s=p−r. An added scalar means one angular sample of a chosen linear form in x with no new unknown phase. Its geometry and scale may be designed freely. Under these assumptions the minimum number of additional scalars giving global injectivity on D is:

* zero if s=0 and no nonzero wrap vector lies in W;
* one if s=0 and there is a nonzero wrap vector in W;
* exactly s if s>0, even if the original data also have discrete wraps.

When s=0, the old wrap subgroup is discrete, because any r independent rows place it inside a full-rank lattice. Only finitely many nonzero wraps meet compact W. One generic new row does not send any of those into 2πZ; zero cannot suffice. When s>0, fewer than s rows leave a common null vector in N, giving local aliases inside the interior. For the matching upper bound decompose x=w+n into N-perpendicular and N coordinates. The projected old wrap set in the compact projection of W is finite (the old map on N-perpendicular has full column rank). Choose a real functional ℓ on N-perpendicular nonzero on each projected nonzero wrap; if there are none use any ℓ. Choose a linear isomorphism T:N→R^s and use the s rows of

    G(w+n) = T n + L ℓ(w) e_1.

A large enough L makes G nonzero on every projected nonzero wrap in W, since Tn is uniformly bounded there and the finite set of nonzero |ℓ(w)| has a positive minimum. For zero projection, G is zero exactly for n=0. Scale the rows by a common small positive factor so the new phases never wrap on W. This retains exact injectivity. The theorem counts freely designed linear phases; it does not say every design or every physically allowed arrangement reaches the count.

## Physical single-line baseline restriction, full-rank static cold-stream network

For two line-resolved velocities (v_1,v_2) in D_0×D_0, D_0 compact with interior in R^d, assume the static uncalibrated data have full spatial rank. They still admit every small common shift. Thus at least d calibrated scalar projections are necessary even if there are no wraps.

For d≥2, exactly d suffice with a suitable mixed-line design. Let H be the finite set of nonzero relative wrap differences in (D_0−D_0)−(D_0−D_0). Choose a real row ℓ nonzero on each h∈H. Choose a row ρ linearly independent of ℓ, and d−2 further rows completing these to a basis of the dual. Measure ℓ and the d−2 further rows on line 1; measure ℓ+ε ρ on line 2 for small positive ε. Scale the individual rows short enough to preclude wrapping on D_0−D_0. If two pairs tie and h_j denotes the change in v_j, then ℓ(h_1)=0 and ℓ(h_2)+ε ρ(h_2)=0. Consequently |ℓ(h_2−h_1)|≤ε sup_{g∈D_0−D_0}|ρ(g)|. Choose ε to make this smaller than min_{h∈H}|ℓ(h)|, so h_2−h_1=0. For a common shift, all d independent measured directions now vanish, so both changes are zero. With H empty the same proof omits the smallness test. If the original wraps have a difference in D_0−D_0, using only one line cannot eliminate them universally, regardless of its calibration precision.

For d=1 with full rank, one calibrated line suffices iff the old spatial wrap subgroup intersects D_0−D_0 only at zero: once that line is fixed, the second has exactly those possible wrap differences. If the intersection is nontrivial, one observable restricted to a single line cannot always suffice, while calibrating one short baseline on each of the two lines does. These are exact minima for the stated class of added measurements. A single reference acquisition can of course return several scalar phase measurements.

## Deterministic noise implication

For a fixed compact-domain design that passes the injectivity test, let F be the augmented matrix of invariant and calibrated rows. Let d_T be Euclidean distance to (2πZ)^k in phase coordinates. There exists c>0 with d_T(Fh,0)≥c ||h|| for all h∈D−D: near zero use the smallest singular value and absence of wrapping, and away from zero use continuity and compactness plus injectivity. If the reported reduced phase vector is within error η of the true one, a nearest feasible vector has parameter error at most 2η/c. The count-optimal mixed design can have small c when ε is small; the theorem does not optimize this conditioning. If the raw phases have torus error η_raw, reduced errors are bounded by ||K||η_raw, so nuisance elimination may amplify noise.

## Replay and scope

The previous exact solution 01-TWO-STREAM-PHASE-GAUGE.md and its Python fixtures cover node gauges, temporal baselines and kinetic line centers. The new fixture script tests finite-torus nuisance elimination, a 3D minimal mixed design and failure of single-line calibration for a relative-wrap example. Neither theorem claims that an arbitrary timing delay, drifting gain or unknown detector response can be treated as these angular nuisance variables.
