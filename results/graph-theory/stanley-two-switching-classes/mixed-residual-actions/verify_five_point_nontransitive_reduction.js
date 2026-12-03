let table=[];
for(let a=0;a<=5;a++){
 const w=27-5*a,s=2n**BigInt(w+2*a)*(a?30n:1n);
 if(s<=22464n)throw Error("support");
 table.push([a,w,String(s)]);
}
let doubles=[0,0],triples=new Set();
for(let x=0;x<16;x++){
 const v=[0,1,2,3].filter(i=>x>>i&1);
 if(v.length===2)doubles[(v[0]^v[1])===1?0:1]++;
 if(v.length===3){
  const t=[0,0];
  for(let i=0;i<3;i++)for(let j=i+1;j<3;j++)t[(v[i]^v[j])===1?0:1]++;
  triples.add(t.join(","));
 }
}
if(doubles.join(",")!=="2,4"||triples.size!==1||!triples.has("1,2"))throw Error("orbits");
if(23328n*6n**9n>=2n**39n||303264n*2n**27n>=2n**66n||
   303264n*24n**9n>=2n**66n||303264n*2n**36n>=2n**66n)throw Error("order");
console.log({table,doubles,triples:[...triples]});
