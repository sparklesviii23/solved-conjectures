import cone,cone34
for fn,a,u,cap,rule,hi in [(cone,.485,.5002,None,"both",4),(cone,.43,.5001,.83,"eig",0),(cone34,.43,.334,.58,"pareto",0)]:
    v,z=fn.symmetric(a,u,0,hi,cap,rule,-1,.003)
    print("candidate",a,u,v,z)
