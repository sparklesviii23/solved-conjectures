# Numerical discovery

[fit.py](fit.py) fits a moment bound on a finite sample of failed or nearly failed simultaneous amplitude tests. The last coefficient is one. The objective minimizes the sampled upper bound on the collision probability with a small regularizer. Positive semidefinite matrices multiply kernels, and their square roots are rounded by [export.py](export.py). The samples include a weight grid, possible ranges of the Gram determinant, edge tests and label collisions. [mesh.py](mesh.py) adds geometric faces. [contact.py](contact.py) adds the boundary parameterized by the three off-diagonal energies of a weighted polar factor, with all three diagonal amplitudes equal. Precision warnings and failed certificates are retained. The final claims use the separate [integer verification](Result.md).

The first fits at [0.82](f.82.log), [0.84](f.84.log) and [0.85](f.85.log) led to a successful [0.82 check](six.log) at $1/6$. Allowing an additional constant radial feature gave the [0.82](o.82.log), [0.83](o.83.log), [0.84](o.84.log) and [0.85](o.85.log) controls. For example, the last run reported a sampled upper value above 0.21, insufficient for the five-label row. No such output gives an upper bound on the physical visibility.

On the first mesh, [0.822](v.822.log), [0.81](v.81.log), [0.8](v.8.log) and [0.84](v.84.log) were rejected at the verification depth limit. The record [for 0.79313](v.79313.log) passed. Geometric faces fixed [0.822](me.822.log), [0.8](me.8.log) and [0.84](me.84.log), while [0.81](me.81.log) and [0.796](me.796.log) still failed. With the extra polar boundary the five tests passed, including [0.81](ce.81.log) and [0.796](ce.796.log). The final certificates use the prefix **c** for these five rows and **t** for 0.79313. Solver results can vary. The submitted JSON files need no discovery packages.

## Optional discovery commands

Use Bash with NumPy, SciPy, CVXPY and Clarabel. Run in a separate copy to avoid replacing submitted data. Some checks in these loops intentionally fail. Run without stopping at those checks.

~~~sh
for v in .82 .84 .85; do SAVE=f$v python fit.py "$v"; done
for v in .82 .83 .84 .85; do OFFSET=1 SAVE=o$v python fit.py "$v"; done
python export.py f.82 six.json 41/50 1/6
python3 -IS check.py six.json
for pair in '.822 1/6' '.81 1/7' '.8 1/8' '.79313 9/80' '.84 1/5'; do
  set -- $pair
  OFFSET=1 SAVE=on$1 python fit.py "$1"
  python export.py on$1 t$1.json "$1" "$2"
  python3 -IS check.py t$1.json
done
for pair in '.822 1/6' '.81 1/7' '.8 1/8' '.84 1/5' '.796 7/60';do
  set -- $pair
  v=$1
  h=$2
  SAVE=m$v OFFSET=1 python mesh.py $v >m$v.log 2>&1
  tail -2 m$v.log
  python export.py m$v m$v.json $v $h
  python3 -IS check.py m$v.json >me$v.log 2>&1
  tail -1 me$v.log
done
for pair in '.822 1/6' '.81 1/7' '.8 1/8' '.84 1/5' '.796 7/60';do
  set -- $pair
  v=$1
  h=$2
  SAVE=c$v OFFSET=1 python contact.py $v >c$v.log 2>&1
  tail -2 c$v.log
  python export.py c$v c$v.json $v $h
  python3 -IS check.py c$v.json >ce$v.log 2>&1
  tail -1 ce$v.log
done
~~~
