# Priority review for entries 581 through 587

Reviewed on 31 December 2026. Each claim is a finite value, a list of finite values or a complete finite distribution. No general solution of a sequence is claimed. No earlier public computation of the listed new values was located. Unindexed and unpublished work remains possible.

The checks used the OEIS source entries and downloadable tables, ordinary web searches, GitHub code and issues including pull requests, and DataCite DOI metadata including Zenodo. Each of the seven OEIS identifiers returned no exact identifier hit in DataCite. Further searches used unformatted decimal values, terminology and spellings below. A negative search result cannot establish worldwide priority.

[Stricker, Complex Systems 32 (2023), pp. 230–233 and Appendix A.1](https://content.wolfram.com/sites/13/2024/01/32-3-1.pdf) covers both Rules 54 and 110. His larger lattices use sampled initial conditions beyond width 22. These empirical cycle lengths do not certify completeness at widths 37 or 38. The finite results below do not address his asymptotic classifications.

## 581 · Rule 54 on a ring

[Ben Branman, A204714](https://github.com/oeis/oeisdata/blob/dd7c14a1e21389ed337666e390d3288dfe58134a/seq/A204/A204714.seq) and its [table](https://oeis.org/A204714/b204714.txt) end at 36. Lars Blomberg provided terms 15 through 36. The [December 2026 entry](https://oeis.org/A204714) still has this endpoint. [A357950](https://oeis.org/A357950) maximizes over all elementary rules through width 35. A [separate study](https://github.com/Bonnie9981/Project-Discovery/blob/7de0f3291247ef9ccce64e688b97f67cd3abe000/records/DISC-0007/literature.md) concerns single-seed transients. The [sequence calculator notes](https://github.com/mattblferrer/sequence-calculator/blob/2bf552b0ba8525a12f2db22a316f675da51cfbae/docs/notes/CA.md) identify expensive sequences. The [jOEIS implementation](https://github.com/archmageirvine/joeis/blob/master/src/irvine/oeis/a204/A204714.java) is an algorithm.

Searches covered A204714(37), Rule 54 cyclic maximum period, rings of length 37, 7363, 17ee22311, and GitHub commits with A204714. No earlier census or maximum of 7,363 located.

## 582 · Rule 110 period spectra

[Hans Havermann, A332718](https://github.com/oeis/oeisdata/blob/40ecb6c02197ffb0e02d362bfb872bcc77d8399b/seq/A332/A332718.seq) and the [companion A332717](https://oeis.org/A332717/b332717.txt) have counts and spectra through width 34. [Trommel's publication record](https://github.com/nulljosh/ergot/blob/main/docs/oeis/A332718.md) and [program description](https://github.com/nulljosh/ergot/blob/main/cs/docs/SEQUENCES.md) reach width 34. [A204371](https://oeis.org/A204371/b204371.txt) reports the maxima through width 36. [V3R1T4S pull request 1173](https://github.com/elder-plinius/V3R1T4S/pull/1173) and its [raw result](https://github.com/elder-plinius/V3R1T4S/blob/main/known-knowns/eca-rule30-rule110-cyclic-max-period/2026-11-19-whosedreams-b467bfd7/how-we-built-it/results/result_impl1.txt) give the width-37 maximum of 4,403. These earlier maxima are checks. The [single-cell table](https://oeis.org/A180001/b180001.txt) gives 76 at width 38 for one specified starting word. [A357950](https://oeis.org/A357950) considers the larger class of all elementary rules and stops at width 35. [Essential Inputs and Memory after Coalescence in Rule 110](https://doi.org/10.5281/zenodo.24435942) treats a seven-cell finite ring.

Searches included the three OEIS identifiers, widths 35 through 38, A204371(38), period spectrum, 10260, 6270, 7fb2cf7d9 and GitHub commits and issues. No earlier width-38 maximum or full list through width 38 located. The main new record at 38 contains fifteen distinct periods, with maximum 10,260.

## 583 · Binary totalistic code 20

[Ben Branman, A205599](https://github.com/oeis/oeisdata/blob/571197984aeda7b8b680fe3a1f6a43f9898cd441/seq/A205/A205599.seq) specifies the radius-two sum rule including the central cell. The [table](https://oeis.org/A205599/b205599.txt) ends at 23. Searches included A205599, totalistic code 20, sums 2 and 4, cyclic maximum periods at width 24 and the exceptional 290 and 330 values at 29 and 30. No published continuation through 32 located. A radius-one elementary rule numbered 20 defines a different map.

## 584 · Chomp

[The original 2013 Rutgers Chomp contest](https://sites.math.rutgers.edu/~zeilberg/math640_13.html) asks for Grundy values for rectangles through the largest attainable side and gives the diagonal through 12. [Patrick Devlin, A225366](https://github.com/oeis/oeisdata/blob/77073cc8105b8042be07ec0d885da5ea5960ff3c/seq/A225/A225366.seq) and its [table](https://oeis.org/A225366/b225366.txt) give square nimbers through side 14 including the October 2026 extension by Andrew Howroyd. The [chomp-fast catalogue](https://github.com/georgeyanceyjr-hash/chomp-fast/blob/308fe5bef1206831c4729f76d0cc241e1d737ef6/docs/chomp-oeis.md) agrees. [Brouwer](https://aeb.win.tue.nl/games/chomp.html) gives background on winning strategies. The square opening at (2,2) is classical. Neither a proof of a winning move nor the distinction between winning and losing determines the exact positive nimber. [A401278](https://oeis.org/A401278) groups diagrams by area through 50, while this square has area 225. The [related formalization](https://doi.org/10.5281/zenodo.24964291) reports Chomp values at small sizes up to 3 by 6 and 4 by 5.

Searches included A225366(15), 15x15, 15 by 15 and 15 × 15 Chomp with Grundy, nimber, nim value and Sprague–Grundy, consecutive values 33,29,18, and GitHub code, commits and issues. No earlier nimber 18 for the 15 by 15 square located.

## 585 · Staircase hexominoes

[Alois P. Heinz, A394479](https://github.com/oeis/oeisdata/blob/09211eb3df212684d905542ce0a35386fb751dd1/seq/A394/A394479.seq) and the [table](https://oeis.org/A394479/b394479.txt) end at 23. [A396311](https://oeis.org/A396311) uses a five-row strip. The associated [polynomial work](https://arxiv.org/abs/2605.03473) concerns general methods. Searches covered stairs or staircase hexomino, Ferrers tile (3,2,1), side 24, A394479 and 28592607555320950560020781182019447473589162. No earlier value for this square located.

## 586 · Fixed V-omino tilings

[Alois P. Heinz, A322495](https://github.com/oeis/oeisdata/blob/571197984aeda7b8b680fe3a1f6a43f9898cd441/seq/A322/A322495.seq) ends at 11 in the [square file](https://oeis.org/A322495/b322495.txt). The [companion rectangular file](https://oeis.org/A322494/b322494.txt) ends at side sum 23, while this square has side sum 24. Searches included both identifiers, standard orientation, V-ominoes, 12 by 12, and 3042688701839256277256. No earlier value located. The earlier array supplies a general enumeration program.

## 587 · Fox walks

[Eric Fox, A401316](https://github.com/oeis/oeisdata/blob/57bbd254e161585873f56950ff19ba6dc4aeb66c/seq/A401/A401316.seq) and the [table](https://oeis.org/A401316/b401316.txt) end at 15. [A400112](https://oeis.org/A400112) forbids consecutive runs of equal length only. Searches covered self-avoiding lattice walks or paths with distinct run lengths or distinct maximal straight segments, A401316(16), 96532352 and adjacent term 21117612. No earlier count of 96,532,352 located.
