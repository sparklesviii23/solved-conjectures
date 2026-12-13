from round_effects import *
if __name__=="__main__":
    d=np.load(src/'corpus.npz')
    todo=[]
    for i in np.where((d["n"]<6)|(d["n"]>9))[0]:
        n=d["n"][i]
        V=d["rays"][i,:n]
        J=score(V,min(n,6))
        for g in J:
            v,t,c,z,res=many(V[g],v=vH)
            if 'Solved' in t and v<-1.e-6 and res<1.e-4:break
        else:
            print("failed",i,n,d["frame_id"][i],flush=True);continue
        todo.append((int(i),V,g))
    data=list(map(one,todo))
    print("extra",len(data),"binary",sum(len(t[2])for t in data),"ternary",sum(len(t[3])for t in data))
    with gzip.GzipFile("extras.json.gz",mode="wb",mtime=0)as out:
        out.write(json.dumps(data,separators=(',',':')).encode("ascii"))
