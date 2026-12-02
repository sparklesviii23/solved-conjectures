let H=0,C=0,K=0; const w=new Set();
for(let h0=0;h0<=27;h0++)for(let h1=0;h1<=27-h0;h1++)
for(let h2=0;h2<=27-h0-h1;h2++){
 const h3=27-h0-h1-h2;if(h1+2*h2+3*h3!==40)continue;
 H++;
 for(let a=0;a<=h1;a++)for(let b=0;b<=h2;b++){
  C++;
  if(h1<h2||h0<h3||h1-a<h3||h2-b<h3||h0<h1-a||h0<h2-b)continue;
  K++;
  if(h0!==h3||h1!==h2+1||h1-a!==h0||h2-b!==h0)throw Error("pattern");
  w.add(a+b);
 }}
console.log({H,C,K,weights:[...w].sort((a,b)=>a-b)});
