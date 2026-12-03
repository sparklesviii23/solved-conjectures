
function fact(q){let s=1n;for(let i=2;i<=q;i++)s*=BigInt(i);return s;}
function check(p,rMax){
const lim=(1<<p)-1,F=Array.from({length:p+1},(_,x)=>fact(x)), sizes=new Uint8Array(lim+1),seen=new Uint8Array(lim+1);
for(let x=1;x<=lim;x++)sizes[x]=sizes[x>>1]+(x&1);
const max={}, examples={}, nOrb={};let orbs=0, cnt=0;
for(let m=1;m<=lim;m++){
 const d=sizes[m];if(d<2||d>(p>>1)||d*(d-1)%(p-1)!==0||seen[m])continue;
 orbs++; nOrb[d]=(nOrb[d]??0)+1;
 const bits=[];for(let i=0;i<p;i++)if(m>>i&1)bits.push(i);
 for(let sc=1;sc<p;sc++){
  let a=0;for(let x of bits)a|=1<<(x*sc%p);
  for(let i=0;i<p;i++)seen[((a<<i)|(a>>(p-i)))&lim]=1;
 }
 const rows=Array.from({length:p},(_,i)=>((m<<i)|(m>>(p-i)))&lim);
 const counts=Array.from({length:rMax+1},()=>new Map());let best=F[p],ir=0;
 function rec(parts,used,r){
  const pp=parts.map(x=>String.fromCharCode(65+sizes[x])).join('');counts[r].set(pp,(counts[r].get(pp)??0)+1);
  if(r===rMax)return;
  for(let i=1;i<p;i++)if(!(used>>i&1)){let pp=[];for(const x of parts){pp.push(x&rows[i]);pp.push(x&~rows[i]);}rec(pp,used|1<<i,r+1);}
 }
 rec([m,lim^m],1,1);
 for(let r=1;r<=rMax;r++)for(const [k,n] of counts[r]){
  let v=BigInt(p*n);for(let z=0;z<k.length;z++)v*=F[k.charCodeAt(z)-65];
  if(v<best){best=v;ir=r;}
 }
 if(max[d]===undefined||best>max[d]){max[d]=best;examples[d]=[ir,m];}
}
return {p,orbs,nOrb,max:Object.entries(max).map(([d,m])=>[d,String(m),examples[d]])};
}
const ans=[check(17,3),check(19,3),check(23,3)];
if(JSON.stringify(ans.map(q=>q.max.map(x=>x[1])))!==JSON.stringify([[],["21275136"],["3399542784"]]))throw Error("design orbit replay");
for(const r of ans){
 const p=r.p,k=BigInt((27*p-1)/2);
 const b=[BigInt(p*(p-1)),...r.max.map(x=>BigInt(x[1]))].reduce((x,y)=>x>y?x:y);
 if(303264n*fact(p)**3n>=2n**(k-1n)||23328n*b**9n>=2n**(k-1n))throw Error("orders");
}
console.log(ans);

