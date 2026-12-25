**Earlier working note. The current report supersedes this material.**

# 406 — A dimension obstruction to nonsplit tensor products


Militaru asks whether both the module and comodule tensor products of finite dimensional semisimple objects are semisimple for every involutory Hopf algebra in characteristic zero. The archive treats special classes of Hopf algebras. The following restriction instead works across all such Hopf algebras, in both categories.

Take simple $M,N$ of dimensions $m\le n$. For any simple subobject or simple quotient $U$ of $M\otimes N$ of dimension $u$, one has $mu\ge n$. In the equality case the inclusion or projection always splits. In particular every simple subobject or quotient of dimension one splits off, a conclusion that needs no splitting-field assumption.

For an inclusion $i:U\to M\otimes N$ the adjoint
\[
 a:M^*\otimes U\longrightarrow N
\]
is nonzero, hence onto. This proves the inequality, and equality makes $a$ an isomorphism. Under $1\otimes a^{-1}$ the inclusion becomes $\operatorname{coev}_M\otimes1_U$. Contract the first two factors by reverse evaluation and divide by $m$. This is an equivariant retraction because $S^2=1$ makes the ordinary vector-space identification $M\simeq M^{**}$ equivariant, and $m$ is invertible. For a quotient $M\otimes N\to U$ the corresponding map $N\to M^*\otimes U$ is injective, and in equality the same evaluation/coevaluation composite in reverse position supplies a section. These arguments use only rigidity, the specified pivotal structure and ordinary dimensions, and apply to finite dimensional comodules as well.

Consequently any nonsimple indecomposable direct summand of $M\otimes N$ has dimension at least $2(\lfloor n/m\rfloor+1)$. Choose a simple subobject and a simple quotient. The composite must be zero since an isomorphism would split the summand. Both dimensions are strictly greater than $n/m$ by the splitting result. For semisimple inputs apply the observation separately to each ordered pair of simple factors.

The argument cannot rule out two larger simple factors in a nonsplit extension. For instance when $m=n=2$ it still allows a four-dimensional indecomposable with a two-dimensional subobject and quotient. Thus the general question remains unresolved here.

Source: [ALGEBRA-8](https://arxiv.org/abs/0906.2479). The prior comparison uses the archived write-up and the ledger.
