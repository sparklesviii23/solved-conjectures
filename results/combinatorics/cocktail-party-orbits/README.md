# 601 · OEIS A350912 - Orientation classes of the cocktail party graph

**Status** · Proved by exact enumeration

[Paper (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Counter](count.cpp) · [Cycle sums](classes.txt) · [Table](table.txt) · [Lean](Proof.lean) · [Verification log](verification.txt)

Count orientations of the cocktail party graph up to isomorphism. The missing perfect matching has $m$ pairs. Each edge has one direction, and there is no degree balance condition.

Twelve pairs

    15108563901832284842147108928729243450254045632961188600303725713152

Thirteen pairs

    163564376945329857726464758211673983005002977878849228114040360687343285219825408

## Prior data

The A350912 table reaches 22 vertices. Pontus von Brömssen identified the column two below the vertex count with orientations of cocktail party graphs. A350913 records row sums.

[Andrew Howroyd, A350912](https://oeis.org/A350912) · [Archived definition](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A350/A350912.seq) · [Row sums, A350913](https://oeis.org/A350913) · [Earlier terms](previous.txt)

## Enumeration

The missing matching is intrinsic. A permutation of its pairs has signed cycles according to the exchange of endpoints around each cycle. A positive cycle of even length reverses an edge and contributes zero. The remaining types give two choices for every orbit of present edges. A second computation uses all vertex permutations and prescribes the total degree at each vertex.

## Exactness and verification

Run [bash verify.sh](verify.sh) with Python 3.10 or later and Elan, a C++17 compiler and GMP with its C++ interface. The environment variable `GMP_PREFIX` can specify the installation prefix. The signed-cycle calculation agrees for every order from one to thirteen pairs. Eleven published cells serve as controls.

The [Lean proof](Proof.lean) verifies the permutation masses and the two orbit counts from the grouped fixed-point sums. The article gives the combinatorial proof. The enumeration is checked by execution.
