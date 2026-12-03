const classification=(()=>{

const perms=[];function go(a,m){if(a.length===6){perms.push(a);return;}for(let i=0;i<6;i++)if(!(m>>i&1))go([...a,i],m|1<<i)}go([],0);
const w=x=>x.toString(2).replaceAll("0","").length;
const pmap=perms.map(p=>Array.from({length:64},(_,x)=>p.reduce((r,j,i)=>r|(((x>>i)&1)<<j),0)));
const classify={};
for(const deg of [1,2,3]){
 const masks=Array.from({length:64},(_,i)=>i).filter(x=>w(x)===deg),seen=new Set();let reg=0,rigid=0,orbs=[];
 function f(start,a,counts){
  if(a.length===6){
   reg++;
   const cols=Array.from({length:6},(_,j)=>a.reduce((r,x,i)=>r|(((x>>j)&1)<<i),0));
   if(new Set(cols).size!==6)return;
   rigid++;
   const s=a.join(',');
   if(seen.has(s))return;let orbit=new Set();for(const t of pmap)orbit.add(a.map(x=>t[x]).sort((a,b)=>a-b).join(','));
   for(const v of orbit)seen.add(v);
   orbs.push(720/orbit.size);return;
  }
  for(let i=start;i<masks.length;i++){
   const x=masks[i],next=counts.map((c,j)=>c+((x>>j)&1));
   if(next.some(c=>c>deg||c+5-a.length<deg))continue;
   f(i+1,[...a,x],next);
  }
 }
 f(0,[],Array(6).fill(0));
 classify[deg]={reg,rigid,orbs:orbs.sort((a,b)=>a-b)};
}
let kinds={};
const e=[];for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)e.push([i,j]);
const em=Array.from({length:6},()=>Array(6).fill(-1));e.forEach(([i,j],k)=>em[i][j]=em[j][i]=k);
const ep=perms.map(p=>e.map(([i,j])=>em[p[i]][p[j]]));
function act(x,p){return p.reduce((r,j,i)=>r|(((x>>i)&1)<<j),0);}
const done=new Set();let ng=0;
for(let g=0;g<(1<<15);g++){
 if(done.has(g))continue;
 const d=Array(6).fill(0);e.forEach(([i,j],k)=>{if(g>>k&1){d[i]++;d[j]++;}});if(d.some(x=>x!==d[0]))continue;
 const K=[],orb=new Set();for(let i=0;i<720;i++){let h=act(g,ep[i]);orb.add(h);if(h===g)K.push(pmap[i]);}
 for(const h of orb)done.add(h);
 if(new Set(K.map(p=>p[1])).size!==6)continue;
 ng++;
 let sub=new Set(),nc=0;for(let q=0;q<64;q++){if(sub.has(q))continue;nc++;for(let p of K)sub.add(p[q]);}
 kinds[d[0]]??=[];kinds[d[0]].push([K.length,nc,g]);
}
return {classify,ng,kinds};

})();
const profiles=(()=>{
const result=(()=>{
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]], orbits=new Map(), cmap=new Map();
const size=w=>[...w].reduce((n,t)=>n+(+t&1)+((+t>>1)&1)+((+t>>2)&1),0);
function rec(rows,min){if(rows.length<6){for(let x=min;x<8;x++)rec([...rows,x],x);return;}
 const w=rows.join('');
 const u=perms.map(p=>rows.map(x=>p.reduce((r,j,i)=>r+(((x>>j)&1)<<i),0)).sort((a,b)=>a-b).join('')).sort()[0];
 cmap.set(w,u);if(!orbits.has(u))orbits.set(u,[]);orbits.get(u).push(w);
}
rec([],0);
function rank(rows,k){let a=rows.map(r=>r.map(BigInt)),l=0;
 for(let j=0;j<k;j++){let i=a.findIndex((r,i)=>i>=l&&r[j]!==0n);if(i<0)continue;[a[i],a[l]]=[a[l],a[i]];
  for(let u=l+1;u<a.length;u++){let x=a[u][j], y=a[l][j]; for(let v=j+1;v<k;v++)a[u][v]=y*a[u][v]-x*a[l][v];a[u][j]=0n;}l++;}
 return l;}
const forced=new Map(), maps=new Map();
for(const [u,ww] of orbits){
 let child=new Map();
 ww.forEach((w,c)=>{
  const rows=w.split('').map(Number);
  for(let i=0;i<6;i++)for(let j=0;j<3;j++)if(rows[i]>>j&1){
   const out=rows.map((x,k)=>k===i?x^(1<<j):x).sort((a,b)=>a-b).join('');
   const v=cmap.get(out);if(!child.has(v))child.set(v,new Map());let m=child.get(v);
   if(!m.has(out))m.set(out,Array(ww.length).fill(0));m.get(out)[c]++;
  }
 });
 const need=[];for(const [v,m] of child)if(rank([...m.values()],ww.length)===ww.length)need.push(v);
 forced.set(u,need);maps.set(u,child);
}
function closure(s){let seen=new Set(s), todo=[...s];
 while(todo.length){for(const v of forced.get(todo.pop()))if(!seen.has(v)){seen.add(v);todo.push(v);}}
 return seen;
}
let large=[],tot=0,usable=0,max=-1,mandatory=0,min=Infinity,mins=[];
for(const u of orbits.keys()){
 if(size(u)<9)continue;tot++;
 const s=closure([u]); if(s.size<min){min=s.size;mins=[u];}else if(s.size===min)mins.push(u);const top=9*size(u)-[...s].reduce((a,v)=>a+size(u)-size(v),0);
 if(s.size<=9){usable++; if(top>max)max=top;} if(s.size<=9&&top>=81)large.push([u,size(u),s.size,top,[...s]]);
}
return {large,tot,usable,max,min,mins,mandatory:[...forced.values()].reduce((s,a)=>s+a.length,0),ord:orbits.size};
})();
return result;

})();
if(classification.ng!==8||JSON.stringify(classification.classify[2].orbs)!=='[12,72]'||JSON.stringify(classification.classify[3].orbs)!=='[4,12,24]'||profiles.ord!==386||profiles.mandatory!==1364||profiles.min!==17||profiles.usable!==0)throw Error('classification');
console.log({classification,profiles});
