const out=(()=>{
'use strict';
const mod=x=>(x+9)%3;
const mats=[];
for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++)if(mod(a*d-b*c))mats.push([a,b,c,d]);
const key=x=>x.join('');
const ix=new Map(mats.map((m,i)=>[key(m),i]));
const I=ix.get('1001');
const mul=mats.map(([a,b,c,d])=>mats.map(([e,f,g,h])=>ix.get(key([mod(a*e+b*g),mod(a*f+b*h),mod(c*e+d*g),mod(c*f+d*h)]))));
function close(gens){
 let a=[I], seen=new Set(a);
 for(let i=0;i<a.length;i++)for(let x of gens){let v=mul[a[i]][x];if(!seen.has(v)){a.push(v);seen.add(v);}}
 return a.sort((x,y)=>x-y);
}
const groups=[[I]],seen=new Set([String(I)]),groupGens=[[]];
for(let i=0;i<groups.length;i++){
 for(let j=0;j<48;j++)if(!groups[i].includes(j)){const g=[...groupGens[i],j],a=close(g),s=a.toString();if(!seen.has(s)){seen.add(s);groups.push(a);groupGens.push(g);}}
}
const w=x=>x?1+w(x&(x-1)):0;
const four=Array.from({length:512},(_,i)=>i).filter(x=>w(x)===4), three=Array.from({length:512},(_,i)=>i).filter(x=>w(x)===3);
const aff=(m,u,v)=>Array.from({length:9},(_,j)=>{
 let [a,b,c,d]=mats[m],x=j%3,y=Math.floor(j/3);return mod(a*x+b*y+u)+3*mod(c*x+d*y+v);
});
const action=(p,x)=>p.reduce((z,q,i)=>z|((x>>i&1)<<q),0);
const fails=[],stats=[];
function check(P,tag){
 let a=new Set(four),orbits=[];
 while(a.size){
  let x=a.values().next().value,orb=new Set(P.map(g=>action(g,x)));
  for(let u of orb)a.delete(u);
  if(orb.size>=8){
   let d=three.map(b=>[...orb].filter(z=>(z&b)===b).length);
   orbits.push({x,orb,d});
  }
 }
 let count=0;
 for(let i=0;i<orbits.length;i++)for(let j=i+1;j<orbits.length;j++){
  const p=orbits[i],q=orbits[j];count++;
  if(p.d.every((x,k)=>x*q.orb.size===q.d[k]*p.orb.size))fails.push([tag,p.x,q.x,p.orb.size,q.orb.size]);
 }
 return count;
}
let full=0,partial=0,checksFull=0,checksPartial=0;
for(let i=0;i<groups.length;i++){
 const L=groups[i],g=groupGens[i],Ps=L.flatMap(m=>[0,1,2].flatMap(u=>[0,1,2].map(v=>aff(m,u,v))));
 full++;checksFull+=check(Ps,['full',L.length,g]);
 if(L.length<3||L.some(j=>mats[j][2]))continue;
 for(let a=0;a<3**g.length;a++){
  let b=g.map((_,j)=>Math.floor(a/3**j)%3);
  const c=new Map([[I,0]]),list=[I];let valid=true;
  for(let u=0;u<list.length&&valid;u++)for(let v=0;v<g.length;v++){
   let x=list[u],y=g[v],z=mul[x][y],e=mod(c.get(x)+mats[x][3]*b[v]);
   if(!c.has(z)){c.set(z,e);list.push(z);}
   else if(c.get(z)!==e){valid=false;break;}
  }
  if(!valid)continue;
  if(list.length!==L.length)throw Error('wrong generated group');
  for(let x of L)for(let y of L)if(c.get(mul[x][y])!==mod(c.get(x)+mats[x][3]*c.get(y)))throw Error('invalid cocycle');
  const P=L.flatMap(m=>[0,1,2].map(u=>aff(m,u,c.get(m))));
  partial++;checksPartial+=check(P,['line',L.length,g,b]);
 }
}
return {linearGroups:groups.length,full,partial,checksFull,checksPartial,fails};
})();
const expected={"linearGroups":55,"full":55,"partial":28,"checksFull":983,"checksPartial":827,"fails":[[["full",8,[1]],27,29,36,18],[["full",8,[2]],27,30,36,18],[["full",4,[3]],29,30,18,18],[["full",4,[21]],27,30,18,18],[["full",8,[23]],27,29,18,36],[["full",4,[29]],27,29,18,18],[["line",6,[37],[0]],89,92,18,18],[["line",6,[37],[1]],75,77,18,18],[["line",6,[37],[2]],75,77,18,18],[["full",16,[0,21]],27,29,18,36],[["full",16,[1,3]],27,29,36,18],[["full",16,[2,3]],27,30,36,18],[["full",8,[3,21]],27,29,18,18],[["full",8,[3,21]],27,30,18,18],[["full",8,[3,21]],29,30,18,18]]};
if(JSON.stringify(out)!==JSON.stringify(expected))throw Error("Unexpected orbit census");
console.log(JSON.stringify(out));
