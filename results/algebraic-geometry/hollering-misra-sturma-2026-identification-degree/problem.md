# Growth of identification degree

Benjamin Hollering, Pratik Misra and Nils Sturma, *Efficient Symbolic Computations for Identifying Causal Effects*, [Definitions 2.8–2.10, Remark 5.3 and Section 8](https://arxiv.org/abs/2604.20516).

Use an acyclic directed part and a symmetric error covariance matrix with free diagonal. Each bidirected edge gives one free off-diagonal error parameter. In the general class a pair can carry both edge types. The bow-free subclass excludes these pairs.

Order all free parameters $\theta$ of a rationally identifiable model. To identify a parameter $q$, use a polynomial identity

$$q\,a(\theta_{\mathrm{earlier}},\Sigma)-b(\theta_{\mathrm{earlier}},\Sigma)=0$$

on the parameterized covariance model. The coefficient $a$ must be nonzero generically. Minimize the maximum total degree of these identities over all orders and choices of identities. How large can this minimum $\mathrm{ID}_G$ be as a function of graph size and structure?

The identities here use only earlier model parameters and observed covariance entries. There are no additional intermediate variables.
