# 96 · Doucha, Question 7.1 - Invariant strictly convex renormings for a single isometry

[Question](problem.md) · [Written proof](paper.pdf) · [LaTeX source](paper.tex) · [Exact checks](verify.py)

The proposed example does not exist. Every surjective linear isometry of a separable Banach space preserves some equivalent strictly convex norm. The argument applies to any abelian group of surjective linear isometries.

The main step concerns the closed absolutely convex hull of an orbit. If it contains two points whose midpoint is the starting vector, those points coincide. Separability then gives countably many invariant seminorms that detect all distinct pairs.

Run **sh verify.sh** with Python 3 to check the coefficient estimate in the proof for small powers. The proof covers all powers and both scalar fields. External review is pending.
