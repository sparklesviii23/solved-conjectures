
function partitions(n,m,p,out){if(!n){out.push(p);return;}for(let j=Math.min(n,m);j;j--)partitions(n-j,j,[...p,j],out);}
const A=[];partitions(9,9,[],A);const closed=[],remain=[];
for(const p of A){
 const g={};for(const j of p)g[j]=(g[j]??0)+1;
 const odd=Object.entries(g).filter(([a,b])=>(+a*b)%2).length;
 const t=p.join('+');
 if(p.length===1){remain.push(t);continue;}
 if(odd!==1||g[7]||g[5]||g[3]===1&&!g[6]||Math.max(...p)<=2||
    g[4]===1&&p.every(i=>i<=2||i===4)||
    g[3]===2&&p.every(i=>i<=3))closed.push(t);
 else remain.push(t);
}
const expected=["9","8+1","6+3","6+2+1","6+1+1+1","4+4+1","3+3+3"];
if(JSON.stringify(remain)!==JSON.stringify(expected))throw Error("partitions");
const tests=[303264n*2n**90n<2n**120n,303264n*4n**27n*2n**27n<2n**120n,
864n*24n**9n<2n**53n,11232n*24n**3n<2n**53n,11232n*2n**36n<2n**53n,
3n**27n>2n*11232n*2n**27n,3n*5n**13n>2n*11232n,
3n**54n>2n*11232n,11232n*6n**18n<2n**80n,
4n**27n>2n*11232n,3n*4n**13n>2n*11232n];
if(tests.includes(false))throw Error("group or Cartesian margin");
console.log({closed:closed.length,remain,tests:tests.length});

