const profiles=(()=>{

const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]], orbits=new Map(), cmap=new Map();
const digits=(t)=>[t%3,Math.floor(t/3)%3,Math.floor(t/9)%3];
const size=w=>w.split(',').reduce((n,t)=>n+digits(+t).reduce((a,b)=>a+b),0);
function rec(rows,min){if(rows.length<3){for(let x=min;x<27;x++)rec([...rows,x],x);return;}
 const w=rows.join(',');
 const u=perms.map(p=>rows.map(x=>p.reduce((r,j,i)=>r+digits(x)[j]*3**i,0)).sort((a,b)=>a-b).join(',')).sort()[0];
 cmap.set(w,u);if(!orbits.has(u))orbits.set(u,[]);orbits.get(u).push(w);
}
rec([],0);
function rank(rows,k){let a=rows.map(r=>r.map(BigInt)),l=0;
 for(let j=0;j<k;j++){let i=a.findIndex((r,i)=>i>=l&&r[j]!==0n);if(i<0)continue;[a[i],a[l]]=[a[l],a[i]];
  for(let u=l+1;u<a.length;u++){let x=a[u][j], y=a[l][j]; for(let v=j+1;v<k;v++)a[u][v]=y*a[u][v]-x*a[l][v];a[u][j]=0n;}l++;}
 return l;}
const forced=new Map();
for(const [u,ww] of orbits){
 let child=new Map();
 ww.forEach((w,c)=>{
  const rows=w.split(',').map(Number);
  for(let i=0;i<3;i++)for(let j=0;j<3;j++){const occ=digits(rows[i])[j];if(occ){
   const out=rows.map((x,k)=>k===i?x-3**j:x).sort((a,b)=>a-b).join(',');
   const v=cmap.get(out);if(!child.has(v))child.set(v,new Map());let m=child.get(v);
   if(!m.has(out))m.set(out,Array(ww.length).fill(0));m.get(out)[c]+=occ;
  }}
 });
 const need=[];for(const [v,m] of child)if(rank([...m.values()],ww.length)===ww.length)need.push(v);
 forced.set(u,need);
}
function closure(s){let seen=new Set(s), todo=[...s];
 while(todo.length){for(const v of forced.get(todo.pop()))if(!seen.has(v)){seen.add(v);todo.push(v);}}
 return seen;
}
let tot=0,usable=0,min=Infinity,mins=[];
for(const u of orbits.keys()){
 if(size(u)<9)continue;tot++;
 const s=closure([u]); if(s.size<min){min=s.size;mins=[u];}else if(s.size===min)mins.push(u);
 if(s.size<=9)usable++;
}
return {tot,usable,min,mins,mandatory:[...forced.values()].reduce((s,a)=>s+a.length,0),ord:orbits.size};

})();
if(profiles.ord!==738||profiles.mandatory!==3116||profiles.min!==26||profiles.usable!==0)throw Error('closure');
if(11232n*12n**9n>=2n**80n||11232n*6n**9n*2n**27n>=2n**80n)throw Error('order');
console.log(profiles);
