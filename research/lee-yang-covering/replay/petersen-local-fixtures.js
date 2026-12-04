'use strict';
// Independently replay the tower fixtures at e^(2J)=2.
const assert=require('node:assert/strict');
const E=[];for(let i=0;i<5;i++)E.push([i,(i+1)%5],[5+i,5+(i+2)%5],[i,5+i]);
function graph(m,perm,dropEdge,dropVertex){
 const edges=E.filter(([u,v])=>`${u},${v}`!==dropEdge&&u!==dropVertex&&v!==dropVertex)
  .flatMap(([u,v])=>Array.from({length:m},(_,s)=>[10*s+u,10*perm(u,v,s)+v]));
 const adj=Array.from({length:10*m},()=>[]);
 for(const [a,b] of edges){adj[a].push(b);adj[b].push(a);}
 const seen=new Set(),C=[];
 for(let i=0;i<10*m;i++)if(i%10!==dropVertex&&!seen.has(i)){
  const q=[i];seen.add(i);
  for(const j of q)for(const y of adj[j])if(!seen.has(y)){seen.add(y);q.push(y);}
  C.push(q.sort((a,b)=>a-b));
 }
 return {edges,C};
}
function measure(n,E,port,a,b){
 const R=Array(n+1).fill(0),I=R.slice(); // all absolute counts <2^(n+|E|)≤2^48
 assert(n+E.length<=53);
 for(let s=0;s<2**n;s++){
  let k=0,j=0;for(let q=s;q;q&=q-1)k++;
  for(const [u,v] of E)j+=1-((s>>u^s>>v)&1);
  R[k]+=2**j;I[k]+=(1-2*(s>>port&1))*2**j;
 }
 let F=0n,P=0n;
 for(let k=0;k<=n;k++){
  const h=n-2*k;let re=1n,im=0n;
  for(let j=0;j<Math.abs(h);j++)[re,im]=[a*re-b*im,b*re+a*im];
  const fac=(a*a+b*b)**BigInt((n-Math.abs(h))/2);
  F+=fac*re*BigInt(R[k]);P+=fac*im*BigInt(Math.sign(h))*BigInt(I[k]);
 }
 return [F,P];
}
function branch(G,S,p,a,b){
 assert(S.indexOf(p)>=0);
 return measure(S.length,G.edges.filter(([x])=>S.includes(x)).map(([x,y])=>[S.indexOf(x),S.indexOf(y)]),S.indexOf(p),a,b);
}
const p4=(u,v,s)=>u===0&&v===1?(s+1)%4:u===5&&v===7?s^1:u===2&&v===3&&s<2?s^1:s;
const g4=graph(4,p4,'0,1');
assert.deepEqual(g4.C.map(c=>c.length),[20,20]);
for (const e of E)if(e.join(',')!=='0,1')assert.equal(graph(4,p4,e.join(',')).C.length,1);
assert.deepEqual(measure(10,E,0,100n,27n)[0],10892451412456521710435568n);
const [[F,P],[Q,S]]=g4.C.map((c,i)=>branch(g4,c,[10,21][i],100n,27n));
assert(F>0n&&Q>0n&&P>0n&&S>0n&&3n*F*Q-P*S<0n);
const p6=(u,v,s)=>u===5&&v===7?s^1:u===2&&v===3&&s<2?s^1:u===4&&v===0?(s+4)%6:u===0&&v===5?[4,0,3,5,2,1][s]:s;
for (const e of E)assert.equal(graph(6,p6,e.join(',')).C.length,1);
const g6=graph(6,p6,undefined,0);
assert.deepEqual(g6.C.map(c=>c.length),[18,18,18]);
assert.deepEqual(measure(10,E,0,25n,7n)[0],8295650737578784768n);
let re=25n,im=7n;
for(const [f,p] of g6.C.map((c,i)=>branch(g6,c,[1,24,45][i],25n,7n))){
 assert(f>0n&&p>0n);
 [re,im]=[re*3n*f-im*p,im*3n*f+re*p];
}
assert(re<0n);
console.log('Petersen: both tower fixtures, all single-edge deletions, exact signs passed.');
