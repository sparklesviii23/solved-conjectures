# Weisfeiler–Leman dimension of graphs of twin-width one

[Paper](paper.pdf) · [LaTeX source](paper.tex) · [Run the checks](verify.sh) · [Verification record](verification.txt)

**Proposed answer.** The dimension is exactly two. This draft concerns finite simple graphs with vertex colors. The comparison graph can be arbitrary. The claim uses the joint pair update of 2-WL in [Heinrich, Lichter, Pakhomenko and Raßmann](https://arxiv.org/abs/2601.05892).

## Argument

The [main proof](PROOF.md) starts with two vertices distinguished by exactly one other vertex. In a prime graph, the color of that ordered pair singles out one endpoint when the other is fixed. Refinement then distinguishes all vertices from a single root. Passing to colored quotients and matching their modules extends identification to the whole graph. Two regular graphs, each augmented by a four-vertex path, give the lower bound.

The [ordering lemma](order.md) derives the interval property used in the proof from a width-one contraction sequence. The [technical audit](audit.md) checks the hypotheses and the refinement convention. The draft awaits independent review and has no Lean formalization.

## Finite checks

Run `bash verify.sh` here with a C++17 compiler available as `g++`. The [checker](check.cpp) enumerates 33,856 labeled graphs and 46,224 permutation diagrams. It compares its output to [the expected counts](results.txt). These examples test the lemmas. The general upper bound rests on the argument in Sections 1–4 of the proof.
