# Standard-library replay of the weighted ball inequality

**Exact, computer-assisted.** The independently written [check.py](check.py) verifies the real-variable inequality of [Pair.md](../qutrit-flagged-jung/Pair.md). Combined with [the geometric argument and matching support bound](../qutrit-flagged-jung/Result.md), this gives the sharp visibility $0.79845220447136\ldots$ for every finite qutrit measurement commuting with one rank-one projector.

The run in [python42.log](python42.log) checked 25,679,192 boxes in 76 tasks. It used the standard library with assertions enabled. Copying just the two verifier files into an empty directory suffices.

~~~sh
here=$(mktemp -d)
cp check.py ../qutrit-flagged-jung/constants.py "$here/"
cd "$here"
python3 -IS constants.py
python3 -IS check.py 5
~~~

The last integer selects the number of worker processes. Every task must finish. The single-chart interface is available for diagnostics. A box limit supplied to that interface raises an exception if the limit prevents completion.

## Arithmetic and coverage

The proof uses the same analytic inequalities and fixed coefficient list as the C++ proof, with Python integers at 42 fractional bits. The interval product splits on the signs of both operands. Every reciprocal enclosure uses floor and ceiling division by positive endpoints. Square roots use integer square roots. The quadratic root for $q$ is evaluated directly. A differentiable expression carries its center value, whole-box value and five interval first derivatives. Interval products enclose both terms of the derivative separately.

A box closes only when an interval lower bound is positive, either directly or after applying the mean value theorem to a nonnegative combination of two necessary tests. Only coordinate selection and performance reporting use floating point. At a zero-area cusp the two signed area bounds avoid differentiating the norm. Near zero shift the identity in the [interval lemma](../qutrit-flagged-jung/Pair.md) removes first-order cancellation.

The first twelve charts run as single tasks. For each of the four remaining charts the angular parameter interval is partitioned into 16 closed intervals by the same sequence of integer endpoints. This explains the different box count from [the C++ checks](../qutrit-flagged-jung/verify.log). Every rejected reciprocal and every undecided node requires both subdivisions. A missing or unresolved task cannot yield success.

From the original directory, running the quick audit below checks 64,009 products against the four-corner calculation and verifies the recorded task inventory, including two deletion or duplication controls. It is an audit of [the log](python42.log) and arithmetic, separate from the full replay.

~~~sh
python3 -IS audit.py
~~~
