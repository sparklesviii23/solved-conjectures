# 321 · Giansiracusa–Kühn–Mereta–Vital, Question 1.9.4 - A tropical ideal with a non-realizable tropical linear space as its variety

**Status: Proved**

The answer is yes. A nonlinear polynomial map in characteristic 13 gives a homogeneous prime ideal. Its tropicalization defines a rank-three tropical linear space on 13 coordinates. The equality includes the points with infinite coordinates.

The proof uses two parallelograms at different scales. A linear realization over a valued field would assign both 52 and 28 to the valuation of one determinant. Thus no such realization exists. The underlying matroid is the uniform matroid $U_{3,13}$. The obstruction concerns its weights.

## Files

- [Question, definitions and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Exact finite checks](verify.py) and [recorded output](verification.txt)

Run `sh verify.sh` here with Python 3.8 or later and `shasum`. The script checks the minors, basis exchanges, cocircuit conditions and the two forced valuations. The paper proves the equality of the varieties and the obstruction over arbitrary valued fields.
