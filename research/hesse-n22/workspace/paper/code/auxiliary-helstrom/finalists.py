from structured import *
def flaggedhesse():
    H,_=hesse(.5)
    f=np.zeros((10,4),complex);f[:9,:3]=H;f[9,3]=1
    p=1+2*(1+4*np.cos(np.pi/9))/6
    h=p-1-np.sqrt(3)/2;m=p-3*h;v=(4*m/3-1+3*h)/(3-h)
    q=(1-v)/4;Q=np.diag([1,1,1,0]);F=np.eye(4)-Q
    A=np.array([v*(Q-3*P)+q*(3*h-1)*F for P in outer(f[:9])]+[(v*(1-h)+q*(1-3*h))*Q])
    return f,A
def main():
    rows=[]
    for d in (3,4):
        w=np.sqrt(2/3) if d==3 else .67058554076
        f=np.eye(d);P=outer(f);R=np.roll(P,1,axis=0)
        jobs=[('coordinate',(f,(np.eye(d)-P)/(d-1)),R)]
        if d==4:
            h=w/2;k=h+(1-w)/3
            # equality of the two candidate costs for the residual same-plane line
            a=(k+h)/(7*k/3+5*h/3)
            jobs += [('double-kink',fixture(4,'double',a),None),('flagged-hesse',flaggedhesse(),None)]
        for name,args,R in jobs:
            row=evaluate(*args,w,R);row.update(d=d,name=name);rows.append(row);print(name,row)
    (out/'extra.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main()
