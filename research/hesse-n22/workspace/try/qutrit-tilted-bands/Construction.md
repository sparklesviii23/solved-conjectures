# Recovering a simulation from the 18/25 bound

For any finite qutrit POVM the [proof](Result.md) gives membership in the convex hull of labelled bases. Here is a terminating way to produce a finite mixture, including a stronger observation about interior points. The general enumeration can be expensive. A fast proposal step is optional.

## Interior after removing zero effects

Drop labels with zero input effect. If just one label remains, use a constant assignment. Otherwise the simulable set has full dimension in the affine space of Hermitian tuples summing to the identity. Subtract the constant assignment to the last label from an assignment moving one rank-one projector to label \(i\). These differences span the direction space, since the rank-one projectors span all Hermitian matrices.

Suppose the depolarized input lies on the boundary. Take a supporting witness whose matrices are not all identical. By the theorem applied to every input, the given input maximizes the witness after depolarization over all POVMs. The duality argument in Section 1 of the proof gives costs \(A_i\) annihilating the original effects. Thus every cost has a kernel. Every labelled basis has nonpositive score. If a cost vanishes and another is nonzero, assign a column in the kernel of the nonzero cost to that label, and the other two columns to the zero cost. Its score is strictly positive. If all costs vanish, invertibility of depolarization makes all witness matrices identical. Both cases are impossible.

Now all costs have positive trace. Use the same contact reduction. The remainder of the proof works under the weak assumption that every labelled basis has nonpositive score. All outer bounds use non-strict inequalities. In the variance argument \(K+J=v(s+t)>0\), even if one of the caps vanishes. The table margin \(10^{-12}\) is strictly positive, contradicting nonpositive scores. Consequently the target lies in the interior.

## Explicit procedure

Fix an integer \(d\ge1\) and the dense field \(K=\mathbb Q(i\sqrt d)\) in the complex numbers. Enumerate pairs of independent three-vectors with entries of the form \(a+i\sqrt d\,b\) for integers \(a,b\), in increasing boxes. For each pair \(x,y\) use the three projectors
\[
 P(x),\quad P(\langle x,x\rangle y-\langle x,y\rangle x),\quad
 I-P(x)-P(\langle x,x\rangle y-\langle x,y\rangle x),
 \quad P(x)=xx^*/\langle x,x\rangle .
\]
These bases are dense by clearing denominators and continuity of orthogonalization at independent inputs. The order of the two vectors in a pair may be fixed by the enumeration since either order approximates the same basis when the target vectors are orthogonal. Include all deterministic assignments of their three columns to the retained labels, including repeats.

At growing finite prefixes, solve the linear feasibility system for nonnegative probabilities summing to one that reproduce all target effects. Termination follows from interiority. Enclose the target strictly inside a small full-dimensional simplex contained in the simulable set. Express its vertices as finite convex combinations of labelled bases. Approximate the finitely many bases sufficiently closely from the dense list to keep strict containment. Some finite prefix contains all the needed columns. A basic feasible solution uses at most \(9(n-1)+1\) terms for \(n\) retained labels. Restore omitted zero labels with no reports.

The algorithm is mathematical over exact reals. [construct.py](construct.py) implements it for valid input POVMs over \(K\), using exact rational phase I with Bland's rule. Each effect is a nine-entry row of Python integers or Fractions. The first three entries are the diagonal. Each subsequent pair gives \((a,b)\) for the upper-triangular entry \(a+i\sqrt d\,b\), in order 01, 02, 12. Call `construct(E, d, accelerate=False)` for the enumeration. The default first tries a NumPy/SciPy proposal, using rationalized polar bases and support from a floating LP. Probability recovery is by exact elimination and every accepted answer must pass [mixture.py](mixture.py). This implementation assumes a valid input POVM.

## Concrete simulation

[hesse.json](hesse.json) contains 73 labelled bases with positive rational probabilities for the Hesse SIC at 18/25. The field parameter is \(d=3\). Each record is a probability string, three zero-based labels, and the two lattice vectors above. The example uses an LP to find a support, followed by exact verification. This visibility is below the known Hesse threshold. The example illustrates extraction, and the universal proof does not depend on it.

```sh
python3 -IS mixture.py
python3 -IS examples.py
```

The [Hesse replay](mixture.log) checks the total probability and all 81 real Hermitian coordinates, and rejects a perturbed weight. [Five additional cases](examples.log) exercise the phase-I fallback without NumPy or SciPy.
