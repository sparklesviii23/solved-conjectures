// Node.js, no packages. Counts for a given n and threshold r.
function counts(n, r) {
  if (r >= n-1) {
    let c=1n;
    for(let i=0;i<n;++i) c=c*BigInt(4*i+2)/BigInt(i+2);
    return [c];
  }
  const cap=(1n<<BigInt(r))-1n;
  let prev=new Map([['0|0|0|0',[0,0,0n,0,[1n]]]]);
  for(let k=0;k<n;++k) {
    const next=new Map();
    function emit(M,h,B,f,v,inc) {
      const key=[M,h,B,f].join('|');
      if(!next.has(key)) next.set(key,[M,h,B,f,[]]);
      const w=next.get(key)[4];
      for(let j=0;j<v.length;++j) w[j+inc]=(w[j+inc]||0n)+(v[j]||0n);
    }
    for(const [M,h,B,f,v] of prev.values()) {
      if(h) emit(M,h-1,B,0,v,f);
      else if(B) {
        const i=BigInt(B.toString(2).length-1);
        emit(M,0,B^(1n<<i),0,v,0);
      }
      for(let d=1;M+d<=n;++d) {
        const shifted=B<<BigInt(d);
        let lost=shifted>>BigInt(r), spill=0;
        while(lost) {lost &= lost-1n; ++spill;}
        const newest=(1n<<BigInt(Math.min(r,d-1)))-1n;
        emit(M+d,h+spill+Math.max(0,d-1-r),(shifted&cap)|newest,1,v,0);
      }
    }
    prev=next;
  }
  const answer=[];
  for(const [M,h,B,f,v] of prev.values()) if(M===n&&!h&&!B) {
    for(let j=0;j<v.length;++j) answer[j]=(answer[j]||0n)+(v[j]||0n);
  }
  return answer;
}

function brute(n) {
  const rows=Array.from({length:n+1},()=>[0n]);
  function visit(a,left) {
    if(left.length) {
      for(const x of left) visit([...a,x],left.filter(y=>y!==x));
      return;
    }
    for(let i=0;i<n;++i) for(let j=i+1;j<n;++j) if(a[i]>a[j]) {
      for(let k=j+1;k<n;++k) if(a[j]>a[k]) return;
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
    const a=counts(n,r), b=exact[r];
    for(let i=0;i<Math.max(a.length,b.length);++i) {
      if((a[i]||0n)!==(b[i]||0n)) throw new Error([n,r,i].join(','));
    }
    ++checked;
  }
}
process.stdout.write(checked+' distributions checked; n=6, r=2: '+counts(6,2).join(', ')+'\n');
