# Broadrick, Agarwal, Van den Broeck and Bläser - Is PVM a strict subset of PHM?

Let $f_n$ be rational valued on the Boolean cube of dimension $n$.

* A Hamming-weight query specifies a partial assignment and an integer $k$. It asks for the sum of $f_n$ over consistent inputs of Hamming weight $k$. PHM requires an exact polynomial-time algorithm for every such query.
* A virtual-evidence query evaluates the unique multilinear extension of $f_n$ at an arbitrary rational vector. PVM requires polynomial time for these queries.

Is the inclusion $\mathrm{PVM}\subseteq\mathrm{PHM}$ strict? The proof uses a Turing machine that reads and writes rationals as binary numerators and denominators.

Source V0518. Oliver Broadrick, Sanyam Agarwal, Guy Van den Broeck and Markus Bläser, [The Limits of Tractable Marginalization](https://starai.cs.ucla.edu/papers/BroadrickArxiv25.pdf), Definitions 4.1 and 5.1, Proposition 5.3 and the first question in §6.
