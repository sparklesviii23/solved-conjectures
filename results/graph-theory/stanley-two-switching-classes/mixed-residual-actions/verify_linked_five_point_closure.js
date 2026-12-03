const result=(()=>{
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]], orbits=new Map(), cmap=new Map();
const size=w=>[...w].reduce((n,t)=>n+(+t&1)+((+t>>1)&1)+((+t>>2)&1),0);
function rec(rows,min){if(rows.length<5){for(let x=min;x<8;x++)rec([...rows,x],x);return;}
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
  for(let i=0;i<5;i++)for(let j=0;j<3;j++)if(rows[i]>>j&1){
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
 if(size(u)<8)continue;tot++;
 const s=closure([u]); if(s.size<min){min=s.size;mins=[u];}else if(s.size===min)mins.push(u);const top=9*size(u)-[...s].reduce((a,v)=>a+size(u)-size(v),0);
 if(s.size<=9){usable++; if(top>max)max=top;} if(s.size<=9&&top>=67)large.push([u,size(u),s.size,top,[...s]]);
}
return {large,tot,usable,max,min,mins,mandatory:[...forced.values()].reduce((s,a)=>s+a.length,0),ord:orbits.size};
})();
if(result.ord!==190||result.mandatory!==559||result.tot!==95||result.usable!==0||result.min!==10||result.mins.join(",")!=="03333")throw Error(JSON.stringify(result));
console.log(result);
