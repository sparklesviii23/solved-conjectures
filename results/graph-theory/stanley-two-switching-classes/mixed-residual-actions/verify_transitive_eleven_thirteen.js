
function pop(x){let s=0;while(x){s+=x&1;x>>=1;}return s;}
function fact(q){let s=1n;for(let i=2;i<=q;i++)s*=BigInt(i);return s;}
function check(p,rMax){
const lim=(1<<p)-1,F=Array.from({length:p+1},(_,x)=>fact(x));
const max={}, examples={}, seen=new Set();
for(let m=1;m<=lim;m++){
 const d=pop(m);if(d<2||d>(p>>1)||seen.has(m))continue;
 const rows=Array.from({length:p},(_,i)=>((m<<i)|(m>>(p-i)))&lim);
 for(const x of rows)seen.add(x);
 const counts=Array.from({length:rMax+1},()=>new Map());let best=F[p],ir=0;
 function rec(parts,used,r){
  const pp=parts.map(pop).join(',');counts[r].set(pp,(counts[r].get(pp)??0)+1);
  if(r===rMax)return;
  for(let i=1;i<p;i++)if(!(used>>i&1)){let pp=[];for(const x of parts){pp.push(x&rows[i]);pp.push(x&~rows[i]);}rec(pp,used|1<<i,r+1);}
 }
 rec([m,lim^m],1,1);
 for(let r=1;r<=rMax;r++)for(const [k,n] of counts[r]){
  let v=BigInt(p*n);for(const q of k.split(','))v*=F[+q];
  if(v<best){best=v;ir=r;}
 }
 if(max[d]===undefined||best>max[d]){max[d]=best;examples[d]=[ir,m];}
}
return [p,Object.entries(max).map(([d,m])=>[d,String(m),examples[d]])];
}
const res=[check(11,4),check(13,4)];
if(JSON.stringify(res.map(x=>x[1].map(y=>y[1])))!==JSON.stringify([["15840","528","176","1320"],["1048320","14976","33696","832","832"]]))throw Error("row check");
for(const [m,b] of [[11,15840n],[13,33696n]]){
 const k=BigInt((27*m-1)/2), f=fact(m);
 if(303264n*f**3n>=2n**(k-1n)||23328n*b**9n>=2n**(k-1n))throw Error("order check");
}
if(10n**4n*6n<=2n*23328n)throw Error("support check");
console.log(res);

