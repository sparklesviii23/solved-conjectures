let reg=0;
for(let mask=0;mask<512;mask++){
 const a=Array.from({length:3},(_,i)=>Array.from({length:3},(_,j)=>(mask>>(3*i+j))&1));
 const r=a[0].reduce((x,y)=>x+y);
 if(!a.every(row=>row.reduce((x,y)=>x+y)===r) ||
    ![0,1,2].every(j=>a[0][j]+a[1][j]+a[2][j]===r))continue;
 reg++;
 if(r===1||r===2){
  const pos=a.map(row=>row.indexOf(r===1?1:0));
  if(new Set(pos).size!==3)throw Error("transport");
 }
}
if(reg!==14)throw Error("count");
const cutoff=2n**39n; const grp=303264n;
const rows=[1,3,9,27].map(d=>[d,grp*6n**BigInt(27/d)>=cutoff,grp*3n**BigInt(27/d)>=cutoff]);
if(JSON.stringify(rows)!==JSON.stringify([[1,true,true],[3,true,false],[9,false,false],[27,false,false]]))throw Error("bound");
console.log({regularMatrices:reg,rows});
