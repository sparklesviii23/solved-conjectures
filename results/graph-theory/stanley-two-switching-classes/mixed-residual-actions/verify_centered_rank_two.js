const out=(()=>{
'use strict';
const mod=x=>(x+9)%3;
const mats=[];
for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++)if(mod(a*d-b*c))mats.push([a,b,c,d]);
const key=x=>x.join('');
const ix=new Map(mats.map((m,i)=>[key(m),i]));
const id=ix.get('1001');
const mul=mats.map(([a,b,c,d])=>mats.map(([e,f,g,h])=>ix.get(key([mod(a*e+b*g),mod(a*f+b*h),mod(c*e+d*g),mod(c*f+d*h)]))));
function close(gens){
 let a=[id], seen=new Set(a);
 for(let i=0;i<a.length;i++)for(let x of gens){let v=mul[a[i]][x];if(!seen.has(v)){a.push(v);seen.add(v);}}
 return a.sort((x,y)=>x-y);
}
const groups=[[id]],seen=new Set([String(id)]),groupGens=[[]];
for(let i=0;i<groups.length;i++){
 for(let j=0;j<48;j++)if(!groups[i].includes(j)){const g=[...groupGens[i],j],a=close(g),s=a.toString();if(!seen.has(s)){seen.add(s);groups.push(a);groupGens.push(g);}}
}
const permutations=mats.map(([a,b,c,d])=>Array.from({length:8},(_,j)=>{
 let x=(j+1)%3,y=Math.floor((j+1)/3);return mod(a*x+b*y)+3*mod(c*x+d*y)-1;
}));
const act=(m,x)=>permutations[m].reduce((z,p,i)=>z|((x>>i&1)<<p),0);
const w=x=>x?1+w(x&(x-1)):0;
const four=Array.from({length:256},(_,i)=>i).filter(x=>w(x)===4);
const three=Array.from({length:256},(_,i)=>i).filter(x=>w(x)===3);
let tested=0,pairs=0,bad=[];
for(const H of groups.filter(x=>x.length>=8)){
 let a=new Set(four),orbits=[];
 while(a.size){
  let x=a.values().next().value,orb=new Set(H.map(g=>act(g,x)));
  for(let u of orb)a.delete(u);
  if(orb.size>=8&&orb.has(255^x)){
   let d=three.map(b=>[...orb].filter(z=>(z&b)===b).length);
   orbits.push({x,orb,d});
  }
 }
 tested++;
 for(let i=0;i<orbits.length;i++)for(let j=i+1;j<orbits.length;j++){
  const p=orbits[i],q=orbits[j];pairs++;
  if(p.d.every((x,k)=>x*q.orb.size===q.d[k]*p.orb.size)){
    bad.push([H.length,p.x,q.x,p.orb.size,q.orb.size,H]);
  }
 }
}
const trans=four.filter(x=>!(Array.from({length:8},(_,j)=>j).some(j=>{
 let u=j+1,opp=mod(-(u%3))+3*mod(-Math.floor(u/3))-1;
 return ((x>>j&1)===1&&(x>>opp&1)===1);
})));
let types=groups.filter(H=>new Set(H.map(g=>act(g,trans[0]))).size===16).map(H=>H.length).sort((a,b)=>a-b);
return {groups:groups.length,tested,pairs,bad,transversalCount:trans.length,transitiveGroupOrders:types,determinants:bad.map(x=>[...new Set(x[5].map(i=>{let [a,b,c,d]=mats[i];return mod(a*d-b*c);} ))])};
})();
const expected={"groups":55,"tested":16,"pairs":8,"bad":[[24,29,30,8,8,[3,4,5,6,7,8,12,14,16,18,21,22,24,26,29,31,33,35,37,39,40,43,44,47]],[8,29,30,8,8,[3,6,12,21,29,31,39,47]]],"transversalCount":16,"transitiveGroupOrders":[16,16,16,48],"determinants":[[1],[1]]};
if(JSON.stringify(out)!==JSON.stringify(expected))throw Error("Unexpected orbit data");
console.log(out);
