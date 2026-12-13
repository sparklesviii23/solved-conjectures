const E="12 23 34 45 56 67 71 36 38 47 57 58 78".split(" "), g=Array.from({length:8},()=>[]);
for(const [a,b] of E) g[a-1].push(b-1),g[b-1].push(a-1);
const G=Array.from({length:64},(_,i)=>g[i>>3].map(x=>8*x+(i&7)).concat(g[i&7].map(x=>(i&~7)+x)));
function distance(y){const d=Array(64).fill(99), queue=[y];d[y]=0;for(const u of queue)for(const v of G[u])if(d[v]===99)d[v]=d[u]+1,queue.push(v);return d;}
const D=G.map((_,y)=>distance(y));
const V=G.map((_,i)=>i);
function id(i){return ''+((i>>3)+1)+((i&7)+1)}

const scale=840;
function cone(r,u,lim,mode) {
 const d=D[r], y=V.find(x=>d[x]===6),S=V.filter(x=>x!==y&&d[x]===D[x][u]+1);
 const children=V.map(()=>[]), wt=[];
 for(const x of S){
   const z=G[r].filter(v=>D[x][v]+1===d[x]).length;
   if(scale%z)throw Error('weight');
   wt[x]=scale/z;
   if(x===u)continue;
   const opts=G[x].filter(v=>d[v]+1===d[x]&&S.includes(v));
   const rank=v=>(mode&1?-1:1)*(mode&2?8*(v%8)+(v>>3):v);
   const p=opts.sort((a,b)=>rank(a)-rank(b))[0];children[p].push(x);
 }
 function insert(map,a,z){const k=a.join(),old=map.get(k);if(!old||z>old[1])map.set(k,[a,z]);}
 function branch(x){
   const per=1<<(6-d[x]), capacity=1<<d[x];let dp=new Map();
   for(let i=0;i<=Math.min(lim,capacity-1);i++)insert(dp,Array(i).fill(per),wt[x]*i);
   for(const child of children[x]){
     let inc=branch(child),upd=new Map();
     for(const [a,i] of dp.values())for(const [b,j] of inc.values()){
       let L=a.concat(b).sort((a,b)=>b-a).slice(0,capacity);
       if(L.length===capacity&&L[capacity-1]===per)continue;
       insert(upd,L,i+j);
     }
     dp=upd;
   }
   if(x===u)return dp;
   let top=new Map();for(let [a,i] of dp.values()){
     let L=[];for(let l=0;l<a.length;l+=2)L.push(a[l]+(a[l+1]||0));insert(top,L,i)
   }
   return top;
 }
 let out=branch(u),cap=Array(64).fill(0);
 for(let [a,i] of out.values()){let bound=a.reduce((s,t)=>s+t,0);cap[bound]=Math.max(cap[bound],i)}
 for(let i=1;i<64;i++)cap[i]=Math.max(cap[i],cap[i-1]);return cap;
}
for(const r of [9,33,36])for(const lim of [1,63]){
 let ys=V.filter(x=>D[r][x]===6); if(ys.length!==1||V.some(x=>D[r][x]+D[ys[0]][x]!==6)) throw Error('antipode');
 let total=Array(64).fill(0);for(const u of G[r]){
   let best=Array(64).fill(1e9);for(let mode=0;mode<4;mode++){
     let q=cone(r,u,lim,mode);best=best.map((x,i)=>Math.min(x,q[i]))}
   total=total.map((x,i)=>x+best[i])
 }
 let residual=Array.from({length:lim===1?32:16},(_,i)=>Math.floor(total[2*i]/scale)-2*i);
 console.log(id(r),lim,residual.join(' '));
 if(Math.max(...residual)>0) throw Error('unresolved');
}

