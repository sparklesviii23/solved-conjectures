from fitrow import *
def gen(T,files):
    boxes=[]
    objs=[Change(load(f)) for f in files]
    for f,obj,end in zip(files,objs,[o.A for o in objs[1:]]+[(6-T)/9]):
        box=[obj.A,end,T,6-9*obj.A]
        I=list(fast_inequalities(obj,obj.A,1))
        rec=fit(obj,I,box)
        rec['file']=f;boxes.append(rec)
    if os.getenv('SAVE'):
        Path(os.getenv('SAVE')+'.json').write_text(json.dumps(boxes,separators=(',',':'))+'\n')
if __name__=='__main__':gen(F(sys.argv[1]),sys.argv[2:])
