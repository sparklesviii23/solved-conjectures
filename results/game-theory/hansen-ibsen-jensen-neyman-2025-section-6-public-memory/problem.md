# Hansen, Ibsen-Jensen and Neyman, Section 6, second public-memory question

Kristoffer Arnsfelt Hansen, Rasmus Ibsen-Jensen and Abraham Neyman, [Stochastic Games with Limited Public Memory](https://arxiv.org/abs/2505.02623), 2025, p. 20.

Fix a finite two-player zero-sum stochastic game and $\varepsilon>0$.
The players observe the state and past actions. They choose the current actions simultaneously.
The opponent can observe the maximizing player's current memory state. The clock is available. The update can use randomness.

Is there one strategy with at most $O(\log(n+1))$ available memory states through stage $n$ that guarantees both of the following against every opponent?

- For all sufficiently large $n$, the expected average reward through stage $n$ is at least the value minus $\varepsilon$.
- The expected lower limit of the realized average rewards is at least the value minus $\varepsilon$.

The separate question about a fixed finite set of private states has different requirements.
