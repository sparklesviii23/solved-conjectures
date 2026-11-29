# Independent checks

- The protocol has 24 leaves, one for each ordered pair of distinct tetrahedral indices and each of the two final guesses.
- The two endpoint Bloch vectors average, with weights 1/4 and 3/4, to Bob's parent Bloch vector. This is the key check ensuring the final step is an actual local POVM rather than only a separable decomposition.
- The final effect operators are pulled back through the positive square-root first Kraus operator. Invertibility holds since the initial Bloch length is 1/sqrt(2), strictly below one.
- SymPy exact arithmetic reconstructs the rotated singlet density matrices, verifies completeness of the product leaf effects and directly evaluates the Born-rule success probability. Re-run `python3 replay.py` using Python with SymPy.
- The separable dual in the paper is independent of the published bound and does not assume a particular form of the optimal measurement. The angle restriction ensures the longitudinal singular value does not exceed the transverse one.
- The Lean file is a separate exact integer source certificate for the finite geometry; the local environment had no Lean executable. It does not certify the full quantum theorem.
- The proposal is [PE5](https://openquantumproblems.com/np/PE5). The [baseline manuscript](https://openquantumproblems.com/research/local-discrimination-entangled-qubits.pdf) explicitly leaves the two-way gap open. No claim of exhaustive priority review.
