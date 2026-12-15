# 247 · Gordeev and Öhman, Problem 56 - A 13 × 40 triple array on 130 symbols

**Status: Proved**

The [array](array.csv) has 13 rows and 40 columns. Each of the 130 symbols occurs four times. No symbol repeats in a row or column. Two rows share ten symbols. Two columns share one symbol. Each row and column share four symbols.

Ten ordered blocks and their translates modulo 13 give the array. The offsets in the proof specify which row receives each symbol in each column.

This resolves Problem 56. It supplies the case $q=3$ of Conjecture 55. The general conjecture remains outside the scope of this proof.

- [Problem and reference](problem.md)
- [Written proof](paper.pdf) and [TeX source](paper.tex)
- [Verification code](verify.py) and [results](verification.txt)

Run `sh verify.sh` here. The code checks the defining conditions on the CSV file and compares all 520 cells with the construction.
