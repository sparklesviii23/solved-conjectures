"""Generate a compact cover. Accepted cells always pass the exact checker."""
from fit import F, fit, here, json

def cover(start,end,eta):
    result=[]
    while start<end:
        width=end-start
        while True:
            row,margin=fit(start,start+width,eta)
            if margin:break
            width/=2
            if width<F(1,100000):raise ArithmeticError((start,width,eta))
        result.append(row)
        start+=width
    return result

if __name__=='__main__':
    data=[]
    for a,b,k in [(0,F(1,3),1000),(0,F(49,1000),300),(F(71,1000),F(246,1000),300),(F(294,1000),F(1,3),300)]:
        rows=cover(F(a),F(b),F(1,k))
        print(a,b,k,len(rows),flush=True)
        data.append(rows)
    (here/'certified.json').write_text(json.dumps(data,indent=1)+'\n')
