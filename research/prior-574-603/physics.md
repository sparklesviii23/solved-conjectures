# Priority review for seven finite enumeration problems

Checked 31 December 2026 in local time. Each claim concerns one integer with labeled positions. No general sequence formula or thermodynamic-limit claim is made. The checks found no earlier publication of these seven integers. Search coverage is necessarily incomplete and cannot establish absolute priority.

## Sources and alternate tables

| ID | Target | Earlier coverage and checks |
|---:|---|---|
| 574 | [A399102(17)](https://oeis.org/A399102) | Andrew Howroyd's [Klein bottle square table](https://oeis.org/A399102/b399102.txt) ends at 16. The [rectangular array A399101](https://oeis.org/A399101/b399101.txt) has 496 entries. Its diagonal at index 481 agrees at side 16. The next diagonal index is 545. |
| 575 | [A399104(17)](https://oeis.org/A399104) | Andrew Howroyd's [Möbius strip square table](https://oeis.org/A399104/b399104.txt) ends at 16. The [rectangular array A399103](https://oeis.org/A399103/b399103.txt) has indices 0 through 560. Index 544 agrees at side 16. The next diagonal index is 612. |
| 576 | [A399351(17)](https://oeis.org/A399351) | Andrew Howroyd's [projective plane table](https://oeis.org/A399351/b399351.txt) ends at 16. The [rectangular array A399350](https://oeis.org/A399350/b399350.txt) has indices 0 through 560. Index 544 agrees at side 16. The next diagonal index is 612. |
| 577 | [A366513(12)](https://oeis.org/A366513) | Eric W. Weisstein's [camel graph table](https://oeis.org/A366513/b366513.txt) ends at 11. The [MathWorld camel graph](https://mathworld.wolfram.com/CamelGraph.html) and [independent vertex set](https://mathworld.wolfram.com/IndependentVertexSet.html) material supplied no larger enumeration. The search also covered the single-color factor 1574377350766. |
| 578 | [A398748(14)](https://oeis.org/A398748) | Christopher Smolen's [double total domination table](https://oeis.org/A398748/b398748.txt) ends at 13. [A398747](https://oeis.org/A398747) tests only the vertices outside the set, whereas A398748 also tests the open neighborhoods of selected vertices. The search included the single-color factor 41900514150525727361. |
| 579 | [A354067(18)](https://oeis.org/A354067) | Alois P. Heinz's [square list](https://oeis.org/A354067/b354067.txt) ends at 16, but [A353963 index 170](https://oeis.org/A353963/b353963.txt) supplies side 17. That term is a reference control. [Kai Liang, Electronic Journal of Combinatorics 33(4), P4.33, DOI 10.37236/14510](https://doi.org/10.37236/14510) lists the range of this tile set on [page 33](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v33i4p33/pdf/#page=33). The side sum 36 lies above the published range through 35. |
| 580 | [A354119(17)](https://oeis.org/A354119) | Alois P. Heinz's [square table](https://oeis.org/A354119/b354119.txt) reaches side 16. Its [rectangular array A354010](https://oeis.org/A354010/b354010.txt) ends at index 44, covering rows through nine. The index of the target would be 170. The mixed tiling results in Liang's paper were checked against this exact tile set. |

The three topological models each have a different edge set. [A027683](https://oeis.org/A027683) has no reversing seam. [A212270](https://oeis.org/A212270) uses a cylinder with a straight seam. [A212271](https://oeis.org/A212271) uses diagonal steps. [Liang's grid survey](https://arxiv.org/pdf/2507.04007v2#page=3) treats the ordinary and cylindrical grids and does not supply these twisted-grid counts. The earlier batch's free triangular lattice, free king graph and three-colorings have different adjacency rules or configurations.

The ordinary monomer, domino and square tiling candidate A353777 was excluded after checking [A352589](https://oeis.org/A352589/b352589.txt). The right tromino, domino and monomer candidate A353934 was excluded after inspecting the [live A353877 file](https://oeis.org/A353877/b353877.txt). Its index range through 405 is longer than indicated by the archived sequence description. Neither excluded family supplies the counts for A354067 or A354119.

## Search record

The definitions, authors and cross-references were checked in [oeis/oeisdata at 68e5078](https://github.com/oeis/oeisdata/tree/68e507827919acaee9083f6f70bef6baa912ae51/seq) and compared with live b-files. Each article links its own archived source. GitHub commit searches covered the seven IDs and the five related rectangular IDs. Code searches used each sequence ID, the full decimal integer and its first 21 digits. Web searches used the exact decimal string, its first 20 digits, graph or tile names, target sizes, alternate tables and searches restricted to GitHub and Zenodo. The two square factors were separately queried. Sequence identifiers also occur as incidental strings in unrelated code. No matching earlier numerical result was returned by these searches.

| ID | File | Exact query |
|---:|---|---|
| 574 | [A399102](../../results/combinatorics/klein-bottle-17/count.txt) | `1396877059750378934795234899387255758480845662866657` |
| 575 | [A399104](../../results/combinatorics/moebius-strip-17/count.txt) | `4367460036619018957594052895404651590378804909727363` |
| 576 | [A399351](../../results/combinatorics/projective-plane-17/count.txt) | `1633133830484380222855853258283891533865681907019179` |
| 577 | [A366513](../../results/combinatorics/camel-12/count.txt) | `2478664042604968600786756` |
| 578 | [A398748](../../results/combinatorics/double-total-domination-14/count.txt) | `1755653086078406715957521705558104024321` |
| 579 | [A354067](../../results/combinatorics/tromino-square-18/count.txt) | `88595428221311592515878229905258282958118576456064134129421645148110060594343457406772` |
| 580 | [A354119](../../results/combinatorics/domino-tromino-square-17/count.txt) | `33577340650414416275610102035360931411175096849334225918733977693960` |
