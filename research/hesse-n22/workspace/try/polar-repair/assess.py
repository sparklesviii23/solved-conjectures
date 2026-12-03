from dual_search import *
ans={}
for d in [3,4]:
    raw=json.loads((p/'stress_random.json').read_text());adv=json.loads((p/'adversaries.json').read_text())
    tasks=[(name,frame('random',d,int(name.split('-')[2]),int(name.split('-')[3]))) for name in raw if name.startswith(f'random-{d}')]
    rec=np.array(adv[str(d)]['frame']);tasks.append(('adv'+str(d),rec[:,:,0]+1j*rec[:,:,1]))
    for name,f in tasks:
        D=prep(f);n=len(f);(val,*_),x=fit(f,D,stages=[(.006/n,50)])
        # Upper bounds suffice to screen, but lower bounds are also computed from these responses.
        results=[]
        for b in range(n):
            (value,W,l,pr),_=fit(f,D,b,stages=[(.005/n,45),(.001/n,45)],initial=x)
            results.append(value)
        ans[name]=results;print(name,max(results),flush=True)
        (p/'fixed_stress.json').write_text(json.dumps(ans))
