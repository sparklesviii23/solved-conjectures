const primes=7;
const perms=[];
function perm(a,seen){if(a.length===7){perms.push(a);return;}for(let j=0;j<7;j++)if(!(seen>>j&1))perm([...a,j],seen|1<<j);}
perm([],0);
const w=m=>m.toString(2).replaceAll('0','').length;
const rot=(m,i)=>((m<<i)|(m>>(7-i)))&127;
const rel={};
for(const m of Array.from({length:127},(_,i)=>i+1).filter(x=>[2,3].includes(w(x)))){
 const rows=new Set(Array.from({length:7},(_,i)=>rot(m,i)));
 let count=0;
 for(const p of perms){
  if([...rows].every(row=>{let y=0;for(let i=0;i<7;i++)if(row>>i&1)y|=1<<p[i];return rows.has(y);}))count++;
 }
 const k=[w(m),count].join(':');rel[k]=(rel[k]??0)+1;
}
const cutoff=2n**93n;
if(23328n*168n**9n>=cutoff||303264n*5040n**3n>=cutoff)throw Error('order');
console.log({permutations:perms.length,rel});
