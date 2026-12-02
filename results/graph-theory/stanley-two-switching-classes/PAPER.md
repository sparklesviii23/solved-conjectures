# Exact switching-deck reconstruction for two sixteen-vertex switching classes

Pomirleanu Vlad-Andrei

**Abstract.** We give exhaustive, integer-exact certificates of single-vertex switching reconstructibility for every graph in two explicit sixteen-vertex switching classes. The classes are spectrally distinct and each has 2,816 graph isomorphism types. This is a finite result, not a resolution of Stanley’s general conjecture.

## 1. Statement and the two seeds

The Seidel matrix Q has zero diagonal, with −1 on edges and +1 on nonedges. Switching a vertex complements all its incidences. The switching deck is the multiset of isomorphism types obtained by one switch at each vertex [1].

Label vertices (i,x), with i,x in {0,1,2,3}. Write xor for bitwise exclusive or and M = (1 2 3), fixing 0. M is linear on the two-bit vectors. For i = 0,1,2, set z = M^(−i)(x xor y) and specify:

```
 Q[(i,x),(i,y)]             = a[z]
 Q[(i,x),(i+1 modulo 3,y)]  = b[z]
 Q[(i,x),(3,y)]             = c[z]
```

Complete by symmetry. The fourth diagonal block is zero on the diagonal and −1 elsewhere. Arrays are indexed from 0 to 3:

```
 Seed    a                b                 c
  A      (0,1,−1,−1)     (−1,−1,1,−1)     (1,−1,−1,−1)
  B      (0,1, 1,−1)     (−1,1,−1,−1)     (1,−1,−1,−1)
```

**Theorem.** Every switch of either seed is determined up to isomorphism by its single-vertex switching deck. Each seed has exactly 2,816 isomorphism types of switches, and the two switching classes are disjoint up to relabeling.

## 2. Reduction to mask orbits

For a mask s let D(s) have diagonal (−1) raised to each bit of s, and put Q(s) = D(s) Q D(s). The vertex (i,x) occupies bit 4i+x. Switching at vertex j toggles bit j; global mask complement leaves Q(s) unchanged.

A signed symmetry consists of a permutation p and signs d(i) for which Q[i,j] = d(i)d(j)Q[p(i),p(j)]. An isomorphism from Q(s) to Q(t) gives these equations with d(i) = (−1)^(s(i)+t(p(i))); conversely these signs and the equations give an isomorphism. When all signed symmetries have constant signs, switch isomorphism types are therefore exactly mask orbits under permutation transport together with global complement.

The twelve known transformations use k in {0,1,2} and any two-bit u. They map (i,x) to (i+k modulo 3, M^k(x) xor u) on the first three blocks and to (3, M^k(x) xor u) on the fourth. Substitution verifies symmetry. The faithful action on the fourth block is the alternating group on four elements: the translations are the identity and the double transpositions, and M is a 3-cycle.

Fix anchor 0. Let R(t)[i,j] = Q[t,i] Q[i,j] Q[t,j] on vertices other than t. An isomorphism R(0) to R(t) extends to a signed symmetry with p(0) = t: choose d(0) = 1 and set d(i) = Q[0,i] Q[t,p(i)]. The anchored equations give all remaining signed equations. Conversely every signed symmetry normalizes this way by a common sign. The exact search gives one anchored isomorphism for each t from 0 through 11, and none from 12 through 15, for both seeds. The twelve listed permutations exhaust that count, so the full signed group is the direct product of the alternating group and the two constant signs.

If a rival shares the switching deck with Q(s), it shares at least one switched card. Align that card’s labels and undo one switch to see that the rival belongs to the same switching class. Thus injectivity on mask orbits proves the stated reconstruction theorem against arbitrary rivals.

## 3. Exact verification

**Anchors.** The checker refines both matrices simultaneously. A vertex’s signature records its previous color and the counts of positive entries to each color, all isomorphism invariants. In an unresolved class one vertex is individualized, branching over every corresponding vertex in the other matrix. At singleton leaves the entire matrix is compared. Therefore the search counts all anchored isomorphisms exactly.

**Decks.** Over all 65,536 masks, assign to every orbit its least mask. For each representative, sort the sixteen orbit labels reached by toggling each bit, retaining repeats. All 2,816 signatures are distinct. The orbit sizes and counts are:

```
 Orbit size            2    6    8    12     24
 Number of orbits      2   10   30   112   2662
```

Burnside’s formula also gives (65,536 + 3·512 + 8·64)/24 = 2,816.

**Distinct classes.** Newton identities from exact matrix traces and synthetic division show that eigenvalue 1 has multiplicity 2 for seed A and zero for seed B. Seed B also has eigenvalue 3 with multiplicity 5. Relabeling and switching act by similarity, so these are distinct classes.

Run python3 verify.py for the complete check. In Proof.lean, kernel reduction verifies preservation of both seeds by the twelve listed permutations, and a separate Lean evaluation recomputes the deck signatures. The Lean kernel theorem does not cover the anchored search, the full exhaustiveness claim, or the graph-theoretic reduction. No priority or general-resolution claim is made.

[1] Richard P. Stanley, Reconstruction from vertex-switching, Journal of Combinatorial Theory, Series B 38 (1985), 132–138. https://math.mit.edu/~rstan/pubs/pubfiles/63.pdf
