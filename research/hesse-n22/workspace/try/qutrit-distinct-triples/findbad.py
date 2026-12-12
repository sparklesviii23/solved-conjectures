from flag import *
import numpy as np
import cvxpy as cp

u = F(59, 125)
p, y = setup(u)
y = np.array(y, float)
v = 0.75125
d = cp.Variable(4, nonneg=True)
z = cp.Variable(2)
h = cp.Variable()
A = [sum(row[k] * d[k] for k in range(4)) for row in y]
J = np.eye(3)
a = (1 - v) / 3
r = cp.Variable()
Z = cp.diag(cp.hstack([z, -cp.sum(z)]))
loss = list(map(float, objective(u))) @ d
cons = [loss <= -0.0003, cp.sum(d[:2]) + 2 * cp.sum(d[2:]) == 1, d >= r]
for i in range(3):
    cons.append(
        A[i] - a * cp.trace(A[i]) * J + Z + (-2 if i == 0 else 1) * h * J >> r * J
    )
    for j in range(3):
        if i != j:
            cons.append(
                A[j] - A[i] + ((1 - 2 * a) * cp.trace(A[i]) - a * cp.trace(A[j])) * J
                >> r * J
            )
prob = cp.Problem(cp.Maximize(r), cons)
print(prob.solve(solver="CLARABEL"), d.value, z.value, h.value)
