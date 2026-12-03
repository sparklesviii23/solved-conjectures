"use strict";
function solve(ps){let P=ps.reduce((a,b)=>a*b,1),rad=1,start=0;let logs=[];
const mod=(x,p)=>(x%p+p)%p;
function inv(x,p){for(let j=1;j<p;j++)if(mod(j*x,p)===1)return j;throw Error("inverse");}
for(let p of ps){const z=mod(3*inv(11,p),p);let m=1,ord=0;do {m=mod(-10*m,p);ord++}while(m!==1);if(ord!==p-1)throw Error('not primitive');logs.push([p,z]);start+=z*rad;rad*=p;}
let pre=new Int32Array(P).fill(-1),by=new Int8Array(P).fill(-1),dis=new Int32Array(P).fill(-1);
const tab=ps.map(p=>[Array.from({length:p},(_,u)=>mod((3-u)*inv(10,p),p)),Array.from({length:p},(_,u)=>mod((1+u)*inv(28,p),p)),inv(2,p)]);
function go(a,X){let h=a,r=0,w=1;for(let i=0;i<ps.length;i++){let p=ps[i],u=h%p,z=tab[i][X][u];if(X===0?z===0:z===tab[i][2])return -1;r+=z*w;w*=p;h=(h-u)/p;}return r;}
let src=go(start,1);if(src<0)return null;let q=[src];dis[src]=1;
for(let i=0;i<q.length;i++){let u=q[i];for(let a=0;a<2;a++){let v=go(u,a);if(v<0)continue;
 if(v===start&&a===1){let s="C";while(u!==src){s=(by[u]?"C":"B")+s;u=pre[u];}return {ps,P,logs,word:"C"+s,length:("C"+s).length,processed:i+1};}
 if(dis[v]<0){dis[v]=dis[u]+1;by[v]=a;pre[v]=u;q.push(v);}
}}
return {ps,P,blocked:true};}
const out=[[17],[17,29],[17,29,31],[17,29,31,43]].map(solve);
if(out.map(v=>v.length).join(',')!=='7,11,18,25')throw Error('bridge lengths');
console.log(out);
