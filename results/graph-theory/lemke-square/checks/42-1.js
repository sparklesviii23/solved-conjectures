function make(){
 const S="vefabcdx",V=[0,1,2,3,4,5,6,7],base="ve vf ea fb fc fd xa xb xc xd".split(" "), extra="ef ab ac ad bc bd cd".split(" ");
 function edge(i,j){return 1<<(Math.max(i,j)*(Math.max(i,j)-1)/2+Math.min(i,j))}
 function code(E){return E.reduce((a,e)=>a|edge(S.indexOf(e[0]),S.indexOf(e[1])),0)}
 const known=[code(base.concat("ab ac ad".split(" "))),code(base.concat("ef ab".split(" "))),code(base.concat("ab ac bd cd".split(" ")))];
 const perm=[];function add(A,T){if(T===0){perm.push(A);return}for(let i=0;i<8;i++)if(T&(1<<i))add(A.concat(i),T^(1<<i))}add([],255)
 const which=[];for(let t of known)which.push(new Set(perm.map(f=>sub(t,f))));
 function sub(t,f){let x=0;for(let i=0;i<8;i++)for(let j=0;j<i;j++)if(t&edge(i,j))x|=edge(f[i],f[j]);return x}
 const table=new Map();
 for(let k=0;k<128;k++){
 let E=extra.filter((e,i)=>(k>>i)&1),c=code(base.concat(E)), types=which.map((a,i)=>[...a].some(t=>(t&c)===t)?"LBC"[i]:"").join("");
 if(!types)continue;
 let rep=1<<29,aut=[],d=[],n=0;
 for(let f of perm){let g=sub(c,f);if(g<rep)rep=g;if(g===c)aut.push(f)}
 if(table.has(rep))continue;
 for(let i=0;i<8;i++){let H=[i],dist=Array(8).fill(9);dist[i]=0;for(let j=0;j<H.length;j++)for(let k=0;k<8;k++)if(k!==H[j]&&(edge(k,H[j])&c)&&dist[k]===9){dist[k]=dist[H[j]]+1;H.push(k)}d.push(dist)}
 let ecc=d.map(a=>Math.max(...a)).join(""),orb=V.filter(i=>!aut.some(f=>f[i]<i)).map(i=>S[i]).join("");
 table.set(rep,{E:E.join(","),types,ecc,orb,c,d})
 }
 return {S,V,table:[...table.values()],edge,base,extra,known,sub,which,perm}
}
const x=make();
const need=(v)=>{if(!v)throw Error('replay')};
const types={};
for(const g of x.table){
 types[g.types]=(types[g.types]||0)+1;
 const h=g.d.map((v,i)=>[i,v.indexOf(3)]).filter(a=>a[1]>=0);
 const geos=(d,t)=>{let edges=[];for(let i=0;i<8;i++)for(let j=0;j<8;j++)if(d[i]===d[j]+1&&(t&x.edge(i,j)))edges.push(i*8+j);return edges};
 const ref=x.table[0].d;
 let flags=new Set();
 for(const [i,j] of h){
   need(g.d[i].filter(u=>u===3).length===1);
   const v=g.d[i].filter(u=>u===1).length===2?i:j, y=v===i?j:i;
   flags.add([v,y].join(','));
   need(g.d[y].filter(u=>u===1).length===4);
   need(x.perm.some(f=>f[0]===v&&f[7]===y&&x.known.some(m=>{let b=x.sub(m,f);return (b&g.c)===b})&&g.d[v].every((u,k)=>u===ref[0][f.indexOf(k)])&&g.d[y].every((u,k)=>u===ref[7][f.indexOf(k)])&&[0,7].every(k=>JSON.stringify(geos(ref[k],x.table[0].c).map(a=>f[a>>3]*8+f[a&7]).sort())===JSON.stringify(geos(g.d[f[k]],g.c).sort()))));
 }
 if(flags.size>1)need(g.types==='C');
}
console.log(x.table.length,types,x.table.filter(v=>v.types.includes('L')).length,x.table.filter(v=>v.ecc.split('3').length===5).length);

