# Zombie damage on cographs

**Original question.** Does the proposed expression for the zombie damage number hold on connected cographs without a universal vertex?

**Source:** [Davila 2026](https://arxiv.org/html/2607.16382v1#S7)

**Research thread:** [Research thread #36](https://github.com/sparklesviii23/solved-conjectures/issues/36).

**Result: proved.** For every finite simple connected cograph without a
universal vertex, zombie damage equals the sum of the two smallest
co-component deficits, where a deficit is the minimum number of nonneighbors
of a vertex inside that co-component.

**Source:** Randy Davila, [The Zombie Damage Number of a Graph, Conjecture 20](https://arxiv.org/html/2607.16382v1#S7).

The survivor's strategy recurses down the cograph's decomposition while
preserving a bound on how much damage it can still force. The paper's
alternating strategy gives the matching upper bound.

- [Full proof](proof.md)
- [Exact finite replay](replay.py) and [output](verification.txt)

The proof is analytic. The replay is a separate check for small graphs,
not a premise of the theorem. No Lean formalization, external refereeing,
or priority claim.
