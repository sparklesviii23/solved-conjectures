
function mod(x,p){return(x%p+p)%p;}function inv(x,p){for(let j=1;j<p;j++)if(mod(j*x,p)===1)return j;throw Error("inverse");}
function solve(ps){let P=ps.reduce((a,b)=>a*b,1),rad=1,start=0;let logs=[];
for(let p of ps){const z=mod(5*inv(27,p),p);let m=1,ord=0;do {m=m*28%p;ord++}while(m!==1);if(ord!==p-1)throw Error('not primitive');logs.push([p,z]);start+=z*rad;rad*=p;}
let pre=new Int32Array(P).fill(-1),by=new Int8Array(P).fill(-1),dis=new Int32Array(P).fill(-1);
function go(a,X){let h=a,r=0,w=1;for(let p of ps){let u=h%p,z=X===0?mod((1-u)*inv(10,p),p):mod((5+u)*inv(28,p),p);if(X===0?z===inv(5,p):z===0)return -1;r+=z*w;w*=p;h=(h-u)/p;}return r;}
let src=go(start,0);if(src<0)return null;let q=[src];dis[src]=1;let ans=null;
for(let i=0;i<q.length;i++){let u=q[i];for(let a=0;a<2;a++){let v=go(u,a);if(v<0)continue;
 if(v===start&&a===0){let s="B";while(u!==src){s=(by[u]?"C":"B")+s;u=pre[u];}return {ps,P,logs,word:"B"+s,length:("B"+s).length,processed:i+1};}
 if(dis[v]<0){dis[v]=dis[u]+1;by[v]=a;pre[v]=u;q.push(v);}
}}
return {ps,P,ans};}
const ans=[[11],[11,13],[11,13,17],[11,13,17,23]].map(solve);
if(JSON.stringify(ans.map(q=>q.length))!=="[6,6,15,31]")throw Error("bridge lengths");console.log(ans);

