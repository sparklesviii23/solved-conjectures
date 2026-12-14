// Run with Node.js. Coefficients are BigInt.
function distribution(n,r) {
  if(!n) return [1n];
  const out=[];
  function subsets(a,b,v) {
    if(v>1) {
      subsets([...a,v],b,v-1);
      subsets(a,[...b,v],v-1);
      return;
    }
    const A=[...a,1],B=b;
    const dp=Array.from({length:A.length+1},()=>Array.from({length:B.length+1},()=>[[],[]]));
    dp[1][0][0]=[1n];
    const add=(to,from,inc)=>{
      for(let k=0;k<from.length;++k) to[k+inc]=(to[k+inc]||0n)+(from[k]||0n);
    };
    for(let i=1;i<=A.length;++i) for(let j=0;j<=B.length;++j) for(let q=0;q<2;++q) {
      const row=dp[i][j][q];
      if(!row.length) continue;
      const last=q?B[j-1]:A[i-1];
      if(i<A.length) add(dp[i+1][j][0],row,+(last-A[i]>r));
      if(j<B.length && B[j]>A[i-1]) add(dp[i][j+1][1],row,+(last-B[j]>r));
      if(i===A.length && j===B.length) add(out,row,0);
    }
  }
  subsets([],[],n);
  return out;
}

function brute(n) {
  const rows=Array.from({length:n+1},()=>[0n]);
  function visit(a,left) {
    if(left.length) {
      for(const x of left) visit([...a,x],left.filter(y=>y!==x));
      return;
    }
    for(let i=0;i<n;++i) for(let j=i+1;j<n;++j) if(a[i]<a[j]) {
      for(let k=j+1;k<n;++k) if(a[j]<a[k]) return;
    }
    for(let r=0;r<=n;++r) {
      const k=a.slice(1).filter((x,i)=>a[i]-x>r).length;
      rows[r][k]=(rows[r][k]||0n)+1n;
    }
  }
  visit([],Array.from({length:n},(_,i)=>i+1));
  return rows;
}

let checked=0;
for(let n=0;n<=9;++n) {
  const exact=brute(n);
  for(let r=0;r<=n;++r) {
    const a=distribution(n,r),b=exact[r];
    for(let k=0;k<Math.max(a.length,b.length);++k) {
      if((a[k]||0n)!==(b[k]||0n)) throw new Error([n,r,k].join(','));
    }
    ++checked;
  }
}
process.stdout.write(checked+' distributions checked; n=6, r=2: '+distribution(6,2).join(', ')+'\n');
