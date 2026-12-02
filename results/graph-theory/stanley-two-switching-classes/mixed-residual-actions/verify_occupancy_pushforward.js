const H=[];
for(let a=0;a<=27;a++)for(let b=0;b<=27-a;b++)
for(let c=0;c<=27-a-b;c++){
  const d=27-a-b-c;
  if(b+2*c+3*d===40) H.push([a,b,c,d]);
}
const child=h=>h.flatMap((x,i)=>i&&x ? [
  h.map((y,j)=>y+(j===i-1?1:j===i?-1:0)).join(",")
]:[]).sort().join(";");
let pairs=0;
for(let i=0;i<H.length;i++)for(let j=0;j<i;j++){
  pairs++;
  if(child(H[i])===child(H[j]))throw Error("equal child supports");
}
if(H.some(h=>h.every((x,i)=>!i||x<=h[i-1])))throw Error("monotone");
console.log({histograms:H.length,distinctPairs:pairs,monotone:0});
