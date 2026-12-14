// Node.js 22+; no dependencies. Exact finite regression, not the proof.
console.log((()=>{

const assert = require('node:assert/strict');
let triples=0,cuts=0,cocycleTets=0;const out=[];
for(let n=5;n<=20;n++)for(let mu=0;mu<=1;mu++){
  const m=2*n, V=Array.from({length:m},(_,i)=>i);
  const b=(v,d)=>{let i=(v>>1)+d,e=v&1;while(i<0){i+=n;e^=mu}while(i>=n){i-=n;e^=mu}return 2*i+e};
  const E=V.map(v=>[b(v,-1)^1,v^1,b(v,1)^1]);
  const key=x=>[...x].sort((a,b)=>a-b).join(",");
  const ns=new Map(E.map((a,v)=>[key(a),v]));
  function disconnects(F) {
    const U=new Set(F), P=new Set([V.find(x=>!U.has(x))]);
    for(const x of P)for(const y of E[x])if(!U.has(y))P.add(y);
    return P.size<m-F.length;
  }
  for(let a=0;a<m;a++)for(let d=a+1;d<m;d++)for(let e=d+1;e<m;e++){
    const F=[a,d,e]; triples++;
    assert.equal(disconnects(F), ns.has(key(F)), `three-cut ${n} ${mu} ${F}`);
  }
  const isDiag=(u,v)=>b(u,-1)===v||b(u,1)===v;
  const isRung=(u,v)=>(u^1)===v;
  const type4=([a,b,c,d])=>{
    let vs=[a,b,c,d];
    if(vs.some((_,i)=>{let x=ns.get(key(vs.filter((_,j)=>i!==j)));return x!==undefined&&!vs.includes(x);}))return true;
    const valid=(u,v,w,z)=>{
      if(!(isRung(u,v)||isDiag(u,v))||!(isRung(w,z)||isDiag(w,z)))return false;
      if([u>>1,v>>1].some(i=>[w>>1,z>>1].includes(i)))return false;
      return !(isRung(u,v)&&isRung(w,z)&&(isDiag(u,w)||isDiag(u,z)));
    };
    return valid(a,b,c,d)||valid(a,c,b,d)||valid(a,d,b,c);
  };
  function c(u,v,w){
    const W=[u,v,w], vals=[];
    for(let i=0;i<3;i++){let [p,q,x]=[W[i],W[(i+1)%3],W[(i+2)%3]];if(isRung(p,q))vals.push(0);
    if(isDiag(p,q))vals.push((p&1)||[p>>1,q>>1].includes(x>>1)?0:b(p,1)===q?1:-1);}
    if(!vals.length)for(let i=0;i<3;i++){let [p,q,x]=[W[i],W[(i+1)%3],W[(i+2)%3]];
       let s=b(p,2)===q?1:b(q,2)===p?-1:0;
       if(s){let h=b(p,s);if(x===(h^1))continue;vals.push((p&1)||[p>>1,q>>1].includes(x>>1)?0:(x===h?-1:1)*s);}}
    if(!vals.length||vals.some(x=>x!==vals[0]))throw Error(`bad triangle n=${n}: ${W} ${vals}`);
    return vals[0];
  }
  let f3=0,faces=new Set();
  for(let a=0;a<m;a++)for(let bb=a+1;bb<m;bb++)for(let c0=bb+1;c0<m;c0++)for(let d=c0+1;d<m;d++){
    const F=[a,bb,c0,d];
    let ok=disconnects(F);cuts++;if(type4(F)!==ok)throw Error(`classification ${n} ${mu} ${F}`);
    if(ok){f3++;for(let j=0;j<4;j++)faces.add(key(F.filter((_,k)=>j!==k)));if(!mu){if(c(bb,c0,d)-c(a,c0,d)+c(a,bb,d)-c(a,bb,c0))throw Error(`cocycle ${n} ${F}`);cocycleTets++;}}
  }
  if(!mu)for(let i=0;i<n;i++){let v=2*i,w=v+1,a=b(v,-1),d=b(w,1);if(c(v,w,d)-c(a,w,d)+c(a,v,d)-c(a,v,w)!==1)throw Error("transport class");}
  if(n<=8)out.push([n,mu,faces.size,f3]);
}
assert.deepEqual([triples,cuts,cocycleTets], [106240,797296,18640]);
return {triples,cuts,cocycleTets,out};

})());
