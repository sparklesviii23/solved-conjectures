# Kościuszko, Problem 3 - Arithmetic progressions in midpoint colourings

Tomasz Kościuszko, [Arithmetic Progressions in Midpoint Colourings](https://arxiv.org/abs/2610.11847v1), Problem 3, page 2.

Partition the integers from 1 through $N$ into color classes $A_1,\ldots,A_k$ and a set $R$ left uncolored.
Require $|R|\ge N/10$.
The midpoint of two members of a single color class must lie outside $R$.

For each admissible pair $(N,k)$, what is the minimum possible value of the longest arithmetic progression in $R$?
A progression has integer first term and positive integer step.
Its length is its number of terms.

The program uses nonempty color classes.
The paper also treats the convention that permits unused colors.
The finite minimum and the asymptotic dependence of its exponent on $k$ are distinct questions.
