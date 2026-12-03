const excluded=new Set(["5+2","5+1+1","4+3","3+2+2","3+2+1+1","3+1+1+1+1","2+2+2+1","2+2+1+1+1","2+1+1+1+1+1","1+1+1+1+1+1+1","4+1+1+1"]);
const partitions=[];function rec(n,m,p){if(!n){partitions.push(p.join("+"));return;}for(let j=Math.min(n,m);j>=1;j--)rec(n-j,j,[...p,j]);}
rec(7,7,[]);
const remain=partitions.filter(x=>x!=="7"&&!excluded.has(x));
if(remain.join(",")!=="6+1,4+2+1,3+3+1"||excluded.size!==11)throw Error("partitions");
if(303264n*2n**63n>=2n**93n||864n*24n**9n>=2n**53n||
   11232n*24n**3n>=2n**53n||11232n*2n**36n>=2n**53n||
   2n*11232n>=2n**27n)throw Error("orders");
console.log({closedNontransitive:excluded.size,remain});
