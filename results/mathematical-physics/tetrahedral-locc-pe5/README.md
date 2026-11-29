# Tetrahedral local discrimination (PE5)

**Proved affirmatively.** A weak tetrahedral measurement by Bob, a conditional trine by Alice, and a final measurement by Bob attain the separable success probability. Two classical messages suffice. The exact probability at the [posed angle](https://openquantumproblems.com/np/PE5) is $(1+1/\sqrt2)/4$. The construction also works for the entire interval $0\le\theta\le\pi/4$.

- [Paper (PDF)](paper.pdf) · [Editable proof](paper.md)
- [Exact Python replay](replay.py) · [Audit and reproduction](AUDIT.md)
- [Lean 4 source](lean/TetrahedralLOCC.lean) · [Lean scope and setup](lean/README.md)

The Lean source covers the finite vector identities, not the quantum-instrument optimality theorem. It was **not kernel-checked** in the production environment. The proof is independent of the illustrative exact replay; priority and lab implementation are not claimed.
