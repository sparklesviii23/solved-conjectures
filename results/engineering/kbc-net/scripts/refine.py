"""Compress equal adjacency rows before the split search. Vlad-Andrei Pomirleanu."""
import numpy as np,pickle
from ortools.sat.python import cp_model
rows,_,identity=pickle.load(open('.cache/rna.pkl','rb'))
old,_=pickle.load(open('.cache/initial.pkl','rb'))
edges,idx,inv,cnt=np.unique(identity>.4,axis=0,return_index=True,return_inverse=True,return_counts=True)
n=len(cnt)
m=cp_model.CpModel()
x=[[m.new_bool_var(f'x{s}_{i}') for i in range(n)] for s in range(3)]
for i in range(n):
 m.add_at_most_one(x[s][i] for s in range(3))
 for j in np.flatnonzero(edges[i,idx[:i]]):
  for s in range(3):
   for t in range(3):
    if s!=t:m.add_bool_or([~x[s][i],~x[t][j]])
v=m.new_int_var(83,100,'fraction')
sizes=[]
for s,(label,c) in enumerate(zip(old,[150,30,40])):
 size=m.new_int_var(0,c,label)
 sizes.append(size)
 m.add(size<=sum(x[s][i]*int(cnt[i]) for i in range(n)))
 m.add(size*100>=v*c)
 for i in range(n):
  chosen={e['id'] for e in old[label]}
  m.add_hint(x[s][i],int(any(rows[j]['id'] in chosen for j in np.where(inv==i)[0])))
m.maximize(2*v+sum(sizes))
solver=cp_model.CpSolver()
solver.parameters.max_time_in_seconds=1500
solver.parameters.num_workers=2
solver.parameters.random_seed=42
class Save(cp_model.CpSolverSolutionCallback):
 def on_solution_callback(self):
  ids={k:[i for i in range(len(rows)) if self.value(x[s][inv[i]])][:self.value(sizes[s])] for s,k in enumerate(old)}
  mx=max(identity[np.ix_(v,w)].max() for k,v in ids.items() for j,w in ids.items() if k!=j)
  assert mx<=.4
  print([len(v) for v in ids.values()],mx,flush=True)
  if self.objective_value>=353:
   pickle.dump(({s:[rows[i] for i in v] for s,v in ids.items()},mx),open('.cache/optimal.pkl','wb'))
print(solver.solve(m,Save()),solver.best_objective_bound)
