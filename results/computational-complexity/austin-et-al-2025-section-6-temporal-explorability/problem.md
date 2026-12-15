# Symbolic temporal explorability games

Pete Austin, Sougata Bose, Nicolas Mazzocchi and Patrick Totzke, [Temporal Explorability Games](https://doi.org/10.4230/LIPIcs.CONCUR.2025.7), CONCUR 2025, Definitions 1–2 and Sections 5–6.

Is there a PSPACE algorithm that decides the winner of every two-player temporal explorability game with symbolic edge availability?

The input gives the directed graph and the owner of each vertex. An existential Presburger formula with a free time variable specifies when each directed edge is available. The owner of the current vertex chooses one available edge. Time starts at zero and increases by one per move. The first player must force a visit to every vertex. There is no separate permission to wait.

The statement concerns general existential formulas. A polynomial bound on the bit length of the common period is an additional restriction.
