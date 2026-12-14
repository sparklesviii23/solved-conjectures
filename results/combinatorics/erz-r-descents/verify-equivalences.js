// Replay all singleton and pair classes. Run with Node.js.
const patterns=['123','132','213','231','312','321'];
const masks=patterns.map((_,i)=>1<<i);
for(let i=0;i<6;i++) for(let j=i+1;j<6;j++) masks.push((1<<i)|(1<<j));
const rc=i=>patterns.indexOf([...patterns[i]].reverse().map(x=>4-Number(x)).join(''));
const flip=m=>patterns.reduce((s,_,i)=>s|((m>>i&1)<<rc(i)),0);
const ranks=(a,b,c)=>[a,b,c].map(x=>1+(x>a)+(x>b)+(x>c)).join('');
const F=Array.from({length:10},()=>Array.from({length:7},()=>masks.map(()=>[])));
for(let n=0;n<=9;n++) {
  function visit(a,left) {
    if(left.length) {
      for(const x of left) visit([...a,x],left.filter(y=>y!==x));
      return;
    }
    let seen=0;
    for(let i=0;i<n;++i) for(let j=i+1;j<n;++j) for(let k=j+1;k<n;++k)
      seen|=1<<patterns.indexOf(ranks(a[i],a[j],a[k]));
    if(seen===63) return;
    for(let r=2;r<=6;r++){
      const d=a.slice(1).filter((x,i)=>a[i]-x>r).length;
      masks.forEach((m,j)=>{if(!(seen&m)){
        const row=F[n][r][j]; row[d]=(row[d]||0)+1;
      }});
    }
  }
  visit([],Array.from({length:n},(_,i)=>i));
}
const signature=(r,j,n)=>JSON.stringify(F.slice(0,n+1).map(row=>row[r][j]));
for(let r=2;r<=6;r++) {
  for(let i=0;i<masks.length;i++) for(let j=0;j<masks.length;j++) {
    if((signature(r,i,r+3)===signature(r,j,r+3))!==(masks[i]===masks[j]||masks[i]===flip(masks[j])))
      throw Error([r,i,j]);
  }
  const i=masks.indexOf(4|16),j=masks.indexOf(8|32);
  if(signature(r,i,r+2)!==signature(r,j,r+2)) throw Error('sharpness');
  const occurrences=a=>a.reduce((s,c,k)=>s+k*c,0);
  if(occurrences(F[r+3][r][0])-occurrences(F[r+3][r][5])!==2) throw Error('singleton');
}
process.stdout.write('13 classes at every cutoff 2–6; sharpness and singleton derivative checks passed.\n');
