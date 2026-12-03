const idx=(a,b,c,d)=>[a,b,c,d].join('');
const canon=([a,b,c,d])=>[a,Math.max(b,c),Math.min(b,c),d];
const all=[];
for(let a=0;a<=3;a++)for(let b=0;b<=3-a;b++)for(let c=0;c<=Math.min(b,3-a-b);c++)all.push([a,b,c,3-a-b-c]);
const nodes=all.map(v=>idx(...v)),both={},out=new Set(),graph=Object.fromEntries(nodes.map(x=>[x,new Set()]));
for(const u of all){
 const [a,b,c,d]=u,k=idx(...u);
 function put(v){
   const c0=canon(v),id=idx(...c0); graph[k].add(id);graph[id].add(k);
   if(u[1]!==u[2]&&c0[1]!==c0[2]){
    if(v[1]<v[2])throw Error("orientation reversed");
    (both[k]??=new Set()).add(id);(both[id]??=new Set()).add(k);
   } else out.add(k+':'+id);
 }
 if(b)put([a+1,b-1,c,d]);if(c)put([a+1,b,c-1,d]);
 if(d){put([a,b+1,c,d-1]);put([a,b,c+1,d-1]);}
}
function component(g,x){let s=new Set([x]),q=[x];while(q.length)for(const y of g[q.pop()])if(!s.has(y)){s.add(y);q.push(y);}return s;}
const mn=Object.keys(both);
if(nodes.length!==13||mn.length!==7||component(graph,nodes[0]).size!==13||component(both,mn[0]).size!==7||out.size===0)throw Error('profile modules');
let ab=[];for(let a=0;a<=27;a++)for(let b=0;b<=27;b++)if(13*a+7*b===27)ab.push([a,b]);
if(JSON.stringify(ab)!=="[[1,2]]"||6227020800n<=22464n||303264n*6n**18n>=2n**93n)throw Error("bounds");
console.log({profiles:nodes.length,mixed:mn.length,outsideOnly:out.size,ab});
