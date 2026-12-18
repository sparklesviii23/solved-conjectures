"""Constrained identity partition. Vlad-Andrei Pomirleanu."""
import numpy as np,pickle
from ortools.sat.python import cp_model
rows,_,identity=pickle.load(open('.cache/rna.pkl','rb'))
n=len(rows)
m=cp_model.CpModel()
x=[[m.new_bool_var(f'x{s}_{i}') for i in range(n)] for s in range(3)]
for i in range(n):
 m.add_at_most_one(x[s][i] for s in range(3))
 for j in np.flatnonzero(identity[i,:i]>.4):
  for s in range(3):
   for t in range(3):
    if s!=t:m.add_bool_or([~x[s][i],~x[t][j]])
v=m.new_int_var(0,100,'fraction')
for s,c in enumerate([150,30,40]):
 m.add(sum(x[s])<=c)
 m.add(sum(x[s])*100>=v*c)
m.maximize(2*v+sum(sum(a) for a in x))
solver=cp_model.CpSolver()
solver.parameters.max_time_in_seconds=240
solver.parameters.num_workers=2
solver.parameters.random_seed=42
class Save(cp_model.CpSolverSolutionCallback):
 def on_solution_callback(self):
  ids={k:[i for i in range(n) if self.value(x[s][i])] for s,k in enumerate(['train','val','test'])}
  if not all(ids.values()):return
  mx=max(identity[np.ix_(v,w)].max() for k,v in ids.items() for j,w in ids.items() if k!=j)
  assert mx<=.4
  print([len(v) for v in ids.values()],mx,flush=True)
  pickle.dump(({s:[rows[i] for i in v] for s,v in ids.items()},mx),open('.cache/optimal.pkl','wb'))
print(solver.solve(m,Save()),solver.best_objective_bound)
