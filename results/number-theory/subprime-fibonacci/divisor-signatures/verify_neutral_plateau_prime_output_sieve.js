
function mod(x,p){return (x%p+p)%p;}
function inv(x,p){for(let j=1;j<p;j++)if(mod(x*j,p)===1)return j;throw Error("inverse");}
function cert(ps,a,b,q,power,denom,steps){
 a=BigInt(a);b=BigInt(b);q=BigInt(q);power=BigInt(power);denom=BigInt(denom);
 if(a**denom*10n**power<q**denom||b**denom*28n**power<q**denom)throw Error("weight");
 const N=ps.reduce((a,b)=>a*b,1), trans=Array.from({length:N},(_,t)=>{
  let vb=0,vc=0,wb=1,bb=true,cb=true;
  for(const p of ps){const z=t%p;t=Math.floor(t/p);
   const zb=mod((1-z)*inv(10,p),p),zc=mod((5+z)*inv(28,p),p);
   if(zb===inv(5,p))bb=false;if(!zc)cb=false;
   vb+=zb*wb;vc+=zc*wb;wb*=p;
  }return [bb?vb:-1,cb?vc:-1];
 });
 let v=trans.map(()=>1n),qpow=1n;
 for(let j=1;j<=steps;j++){v=trans.map(([u,w])=>(u<0?0n:a*v[u])+(w<0?0n:b*v[w]));qpow*=q;}
 let max=v.reduce((x,y)=>x>y?x:y);if(max>=qpow)throw Error("contraction");
 return {ps, N, steps, ratioUpperPpm:String((1000000n*max+qpow-1n)/qpow)};
}
const out=[
 cert([11],588844,464680,1000000,23,100,10),
 cert([11,13,17],630958,513534,1000000,1,5,14),
 cert([11,13,17,19],660694,548924,1000000,9,50,17)
];console.log(out);

