# Rota’s conjecture for gaussoids

**Source.** Tobias Boege, [The Gaussian conditional independence inference problem](https://opendata.uni-halle.de/bitstream/1981185920/88227/1/Boege_Tobias_Dissertation_2022.pdf), doctoral dissertation, 2022, Section 4.5, Question 4.49, printed page 77. See also Definitions 1.7, 3.2 and 4.27.

## Question

For each prime power $q$, does a finite list of forbidden minors characterize the conditional independence patterns realizable over $\mathbb F_q$, up to relabelling?

A realization is a symmetric matrix $M$ with all principal minors nonzero. For distinct variables $i,j$ and a conditioning set $K$ disjoint from them, the statement $(ij\mid K)$ holds exactly when $\det M_{iK,jK}=0$.

Deletion removes a variable from the available statements. Conditioning removes it and includes it in the conditioning set of each old statement used to define the new pattern. A sequence of these operations gives a minor.

## Scope

The dissertation treats $q=2,3$. This note covers every prime field and proves an optimal bound of four variables for $q=4$. It does not answer the question for $q=p^d$ with $d>1$ and $q\ne4$.
