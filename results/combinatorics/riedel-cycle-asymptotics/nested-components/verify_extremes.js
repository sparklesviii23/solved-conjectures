// Run with Node.js. Counts of labeled nested cycle partitions use exact BigInt arithmetic.
// Caps are separately on an individual cycle and on the total size of its component.
function exactCount(n, lengthCap=n, sizeCap=n) {
 const cap=Math.min(n,sizeCap);
 const factorial=[1n]; for(let j=1;j<=n;j++)factorial.push(factorial[j-1]*BigInt(j));
 const component=Array(cap+1).fill(0n); component[0]=1n;
 for(let j=1;j<=Math.min(cap,lengthCap);j++)for(let k=cap;k>=j;k--)
   component[k]+=factorial[k]/(BigInt(j)*factorial[k-j])*component[k-j];
 const total=Array(n+1).fill(0n); total[0]=1n;
 for(let k=1;k<=n;k++)for(let j=1;j<=Math.min(k,cap);j++)
   total[k]+=factorial[k-1]/(factorial[j-1]*factorial[k-j])*component[j]*total[k-j];
 return total[n];
}

function brute(n,l,m){
 const p=Array(n).fill(-1),used=Array(n).fill(false);
 let count=0n;
 function perm(i){
 if(i<n){for(let j=0;j<n;j++)if(!used[j]){p[i]=j;used[j]=true;perm(i+1);used[j]=false;}return;}
 const visited=Array(n).fill(false),lengths=[];
 for(let j=0;j<n;j++)if(!visited[j]){
 let k=j,s=0;do{visited[k]=true;s++;k=p[k]}while(k!==j);
 if(s>l)return;
 lengths.push(s);
 }
 const groups=[];
 function group(k){
 if(k===lengths.length){count++;return;}
 const s=lengths[k]; if(s>m)return;
 for(const g of groups)if(g.sum+s<=m&&!g.seen.has(s)){g.sum+=s;g.seen.add(s);group(k+1);g.sum-=s;g.seen.delete(s);}
 groups.push({sum:s,seen:new Set([s])});group(k+1);groups.pop();
 }
 group(0);
 }
 perm(0);
 return count;
}

let checked = 0;
for (let n = 1; n <= 7; n++) {
  for (let lengthCap = 1; lengthCap <= n; lengthCap++) {
    for (let sizeCap = 1; sizeCap <= n; sizeCap++) {
      const actual = exactCount(n, lengthCap, sizeCap);
      const expected = brute(n, lengthCap, sizeCap);
      if (actual !== expected) throw Error(`mismatch at ${n}, ${lengthCap}, ${sizeCap}`);
      checked++;
    }
  }
}
const totals = Array.from({length: 7}, (_, i) => exactCount(i + 1).toString());
if (totals.join(",") !== "1,2,9,44,270,2064,17682") throw Error("unrestricted totals");
const n = 128, cycleCutoff = 24, sizeCutoff = 32;
const denominator = exactCount(n);
const fraction = numerator => Number(numerator * 10n ** 16n / denominator) / 1e16;
console.log({
  checked,
  totals,
  n,
  cycleCutoff,
  sizeCutoff,
  componentProbability: fraction(exactCount(n, n, sizeCutoff)),
  cycleProbability: fraction(exactCount(n, cycleCutoff, n)),
  jointProbability: fraction(exactCount(n, cycleCutoff, sizeCutoff)),
});
