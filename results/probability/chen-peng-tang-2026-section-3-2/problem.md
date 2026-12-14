# Prior-agnostic robust forecast aggregation

Zhi Chen, Cheng Peng and Wei Tang, [Prior-Agnostic Robust Forecast Aggregation](https://arxiv.org/abs/2604.24517), Section 2 and Section 3.2, Theorems 3.2 and 3.4.

A hidden parameter takes two unknown values in $[0,1]$. The outcome given the parameter is Bernoulli with this mean. Two signals are independent conditional on the parameter. Each expert reports its conditional mean given one signal.

Find the infimum over aggregation rules of the worst expected squared difference from the conditional mean given both signals. The rule sees only the two reports. The endpoints, prior and signal laws are unknown. The value sought is for the unrestricted problem.
