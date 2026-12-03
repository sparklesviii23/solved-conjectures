"""Diagnostic LP retaining x=1 and the certified high-group concentration cut."""
from pathlib import Path
code=(Path(__file__).parent/'edge_fit.py').read_text().split("if __name__=='__main__'")[0]
source=code.replace('np.meshgrid(axis[:-1],axis,axis', 'np.meshgrid(axis,axis,axis')
source=source.replace('sol=linprog(np.r_[.96*', '''if concentration:
            cluster_mean=np.array([x if i==j==1 else 0 for i,j,x,Y,Z in Tags])
            cuts=np.vstack([cuts,np.r_[-cluster_mean,0,0]])
            rhs=np.r_[rhs,-367003308493/375449719338]
        sol=linprog(np.r_[.96*''')
exec(compile(source,__file__,'exec'))
for concentration in (False,True):
    r=fit(4,.1801,.3234,.6667,.1922,den=24,mixture=True)
    print('high-group concentration',concentration,'fixed-mixture LP',r and r[0],flush=True)
    if r:
        (here/('extended-cut-'+str(concentration)+'.json')).write_text(json.dumps(r[1]))
