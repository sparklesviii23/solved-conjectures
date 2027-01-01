# Priority review for entries 588–594

Reviewed on 2026-12-31 local time. Each question concerns named exact finite counts. Existing general algorithms and prior values are distinguished below. The searches found no earlier public table giving any of the stated target values. Unindexed work, private computations and results under different descriptions could remain undiscovered.

## Scope of the checks

The [OEIS database snapshot](https://github.com/oeis/oeisdata/tree/68e507827919acaee9083f6f70bef6baa912ae51) and [stripped sequence data](https://oeis.org/stripped.gz) establish the stored values and last indices. None of the seven source records specifies a separate longer b-file. Direct HTTP access to some generated b-files was blocked by the site. The archived records, published terms and indexed OEIS pages form the basis for the cutoffs. The larger numerical answers were also checked as individual terms in the complete stripped dataset.

GitHub searches covered each sequence identifier, relevant mathematical keywords, exact numerical pairs and matching issue text. Two likely sources of extensions were checked directly, [jOEIS](https://github.com/archmageirvine/joeis) and [OEIS sequence audit](https://github.com/Siddhartha-Mahajan/oeis-sequences-audit/tree/main/entries/exact_terms). Site-wide searches found one additional set of terms for the entropy problem and an implementation of the circular triple-sum problem. No relevant open or closed issue supplied a target count. The [Zenodo metadata query](https://zenodo.org/api/records?q=%22A006948%22%20OR%20%22A091990%22%20OR%20%22A117541%22%20OR%20%22A090931%22%20OR%20%22A115613%22%20OR%20%22A206477%22%20OR%20%22A222320%22&size=10) returned no records. A second query covering open Skolem sequences, reduced magic borders, zero entropy permutations and sum-rich circular permutations also returned none.

## 588 · Zero-entropy permutations

[Ethan Coven’s A006948](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A006/A006948.seq) reaches length 11. [Block, Blokh and Coven (1995)](https://doi.org/10.1142/S0218127495001009) give the underlying interval-dynamical problem. [Sean A. Irvine’s code](https://github.com/archmageirvine/joeis/blob/e5f0d4137844a7aa979cc056793092127e2fe33f/src/irvine/oeis/a006/A006948.java) tests interval matrices. The [September 2026 sequence audit](https://github.com/Siddhartha-Mahajan/oeis-sequences-audit/tree/0da016565a2069af594324c2b3a91fe436605c6d/entries/exact_terms/A006948) explicitly gives 64876, 195726 and 619266 through length 14, using the same two broad enumeration methods. These three terms are prior data. Searches for zero entropy permutations at lengths 15 and 16 and for the pair 1898940 and 6043968 produced no relevant earlier values. The two independent counters agree on every first-image class.

## 589 · Reduced magic borders

[Reinhart’s A091990](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A091/A091990.seq) stops at 13 and requests more terms. Searches covered reduced magic borders, magic border enumeration of order 14, the preceding even value 695025466 and the target 122505829164. Construction references such as [Bordered magic squares](https://arxiv.org/abs/math/0305271) address construction and classifications. The result here counts all reduced borders under the A091990 convention. The six-role transfer and reflected half-polynomial give the same ordered count before dividing by two.

## 590 · Quet’s two coprimality conditions

[Resta’s A117541](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A117/A117541.seq) reaches 15. Searches for Quet, SeqFan, adjacent coprimality in a permutation and inverse, and the pair 4975079 and 15034842 returned no later count. [A076220](https://oeis.org/A076220) omits the inverse constraint. [A117542](https://oeis.org/A117542) adds endpoint adjacency. The present value is 15034842 for the linear order at 16, verified by prefix and parity searches.

## 591 · Perry’s circular parity-alternating words

[Perry and Heinz’s A090931](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A090/A090931.seq) reaches 8. The program and example establish the odd-first convention. [A092254](https://oeis.org/A092254) omits the closing test. Searches covered parity-alternating permutations with forbidden successions, the ménage problem, forbidden Hamilton paths in complete bipartite graphs, and the pairs 21536080 and 1823469948, then 1823469948 and 188617746780. The inclusion-exclusion formula evaluates terms 9 through 20. Direct subset recursion independently recovers both new initial values. Priority is limited to the exact entries. The contraction technique itself is standard.

## 592 · Eight-term prime progressions

[T. D. Noe’s A115613](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A115/A115613.seq) ends with 140667 below ten million. Searches for eight-prime progressions below one hundred million, published prime progression tables, and 4513153 with 140667 returned references to record progressions and the [general problem](https://mathworld.wolfram.com/PrimeArithmeticProgression.html), with no corresponding target count. The computation counts every increasing progression below the bound, including parts of longer progressions. A second sieve and independent binary doubling confirm all 48 classes, totaling 4513153.

## 593 · Butler’s 3-sum-rich circles

[Butler’s paper](https://www.gathering4gardner.org/g4g10gift/math/Butler_Steve-Backwards_Addition.pdf) lists order 11 for width three. [A206477](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A206/A206477.seq) goes through order 13. Gregory Morse’s [general jOEIS implementation](https://github.com/archmageirvine/joeis/blob/032bf2d3376e3f9db11cfb3799781acc36f4a76e/src/irvine/oeis/CircularDistinctWindowSumPermutations.java), committed 2026-12-12, can count this family by prefix search. The source does not tabulate the new counts. Searches for sum-rich circular permutations, the triple-window width, 107052558 with 11006509 and 1088260443 with 107052558 found no publication of the two values. Complementary path joins and a separate prefix enumeration return 107052558 and 1088260443, respectively at orders 14 and 15.

## 594 · Burrill–Yen open Skolem sequences

[Burrill and Yen, Definition 2 and Section 6](https://arxiv.org/abs/1301.6424v1), report a memory limit at 16. The same final entry of 234225 for order 15 appears in [Sloane’s A222320](https://github.com/oeis/oeisdata/blob/68e507827919acaee9083f6f70bef6baa912ae51/seq/A222/A222320.seq). Searches for open Skolem sequences, rainbow matchings of distinct lengths, 619672 paired with 2342256, and the successive values 9087024, 36212612 and 616946648 found no matching publication. The two enumerations correct order 15 to 2342256. The four subsequent counts are 9087024, 36212612, 147697928 and 616946648. All matching-size profiles agree.
