# 191 · Küstner, Open Problem 4.20 - A counting rule for rational q-Fibonacci Catalan numbers

**Status: Proved**

For positive m and n with greatest common divisor 1 or 2, the coefficient of q to the power t counts selected partitions of t. The parts are Fibonacci numbers. A rule for colored matchings selects the partitions.

The proof uses a bound for sums of Fibonacci numbers. This bound gives enough polynomial relations on each subset of variables. Their quotient has the required generating function. The matching rule selects a basis in each degree.

The rule is finite. It can require many matchings, even for small inputs.

- [Question and source](problem.md)
- [Written proof](paper.pdf) and [LaTeX source](paper.tex)
- [Small examples and arithmetic checks](verify.py) and [record](verification.txt)

Run `sh verify.sh` in this folder.
