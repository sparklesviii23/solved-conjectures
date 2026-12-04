# Exact K3,4 triple-cover certificate

Scope: all 3-sheet covers of K3,4 with uniform Ising coupling J=log 2. Source Watanabe, arXiv:2612.02542v1, Conjecture 1, Remark 7.26, and Appendix D. Nontrivial connected covers have strict inequality, as certified below. Disconnected covers are disjoint unions of three copies (trivial) or a connected two-sheet cover plus a copy (known strict case). The full covering conjecture remains open.

For q=e^(−2J), the reciprocal activity polynomial has terms q^(cut size) z^(number of positive spins). On odd order divide by 1+z, obtaining z^d L(z+z^−1). Larger Y=2 cos(2t) means earlier first zero. Verified all connected covers have L_H(181/100)<0 and L_H(2)>0, whereas all coefficients of the Taylor polynomial of L_G about 181/100 are positive. Exact worst (largest) scaled cover value is −122329603632057977049284787797770840571904. 112 orbit reps account for all 46,466 connected normalized labels; 190 disconnected labels complete all 6^6 possible labels. The following ES2022 script can be extracted from this code block and run using Node. No packages.

```js
function verifyLeeYang() {
  // For K3,4, ab initio check every 3-sheet cover at q=e^(-2J)=1/4.
  const assert = (ok, where) => { if (!ok) throw Error(where); };
  function permutations(n) {
    return n === 0 ? [[]] : permutations(n - 1).flatMap(a =>
      Array.from({length:n}, (_,i) => [...a.slice(0,i),n-1,...a.slice(i)]));
  }
  const S=permutations(3).sort((a,b)=>a.join('').localeCompare(b.join('')));
  const mul=S.map(p=>S.map(q=>S.findIndex(r=>r.every((v,i)=>v===p[q[i]]))));
  const inv=S.map((_,i)=>mul[i].indexOf(0));
  const rows=permutations(3), cols=permutations(4);
  function decode(x) {
    const a=Array(12).fill(0);
    for(let i=1;i<3;i++) for(let j=1;j<4;j++) {
      a[4*i+j]=x%6; x=(x-x%6)/6;
    }
    return a;
  }
  // Normalize spanning-tree edges (first row + first column) to identity.
  // Permutations a_ij map a left sheet to a right sheet. For arbitrary labels,
  // choose alpha_i=a_00^-1 a_i0 and beta_j=a_0j^-1 so beta_j a_ij alpha_i^-1
  // is identity on the tree. Apply base row and column relabeling first,
  // normalize again, then conjugate by every common sheet permutation.
  function action(a,l,r,s) {
    let z=0,m=1;
    for(let i=1;i<3;i++) for(let j=1;j<4;j++) {
      const v=mul[inv[a[4*l[0]+r[j]]]][
        mul[a[4*l[i]+r[j]]][mul[inv[a[4*l[i]+r[0]]]][a[4*l[0]+r[0]]]]];
      z+=mul[s][mul[v][inv[s]]]*m;
      m*=6;
    }
    return z;
  }
  function connected(a) {
    let x=1;
    while(true) {
      let y=x;
      for(const p of a) for(let i=0;i<3;i++) if(x&(1<<i)) y|=1<<S[p][i];
      if(y===x)return x===7;
      x=y;
    }
  }
  const labels=new Map(), reps=[];
  for(let x=0;x<6**6;x++) if(!labels.has(x)) {
    const a=decode(x), yes=connected(a);
    if(yes) reps.push(x);
    for(const l of rows) for(const r of cols) for(let s=0;s<6;s++) {
      const y=action(a,l,r,s);
      assert(!labels.has(y)||labels.get(y).rep===x,'orbits overlap');
      labels.set(y,{rep:x,yes});
    }
  }
  assert(labels.size===46656,'orbit coverage');
  assert(Array.from(labels.values()).filter(o=>o.yes).length===46466,'connected total');
  assert(reps.length===112,'orbit total');

  // Positive factor B^{|E|} times the activity polynomial at q=A/B:
  // a configuration contributes B^{same} A^{diff} z^{#plus}. Sum over left
  // assignments; conditionally each right vertex has independent two terms.
  function polynomial(a,m,A,B) {
    const l=3*m,r=4*m,n=l+r, inc=Array.from({length:r},()=>[]);
    for(let i=0;i<3;i++) for(let j=0;j<4;j++) for(let s=0;s<m;s++) {
      const t=m===1?0:S[a[4*i+j]][s];
      inc[j*m+t].push(i*m+s);
    }
    let p=Array(n+1).fill(0n);
    const weights=Array.from({length:4},(_,i)=>B**BigInt(3-i)*A**BigInt(i));
    for(let mask=0;mask<2**l;mask++) {
      let plus=0;for(let i=0;i<l;i++) plus+=(mask>>i)&1;
      let w=[1n];
      for(const neighbors of inc) {
        const d=neighbors.reduce((sum,i)=>sum+((mask>>i)&1),0);
        const next=Array(w.length+1).fill(0n);
        for(let i=0;i<w.length;i++) {
          next[i]+=w[i]*weights[d];next[i+1]+=w[i]*weights[3-d];
        }
        w=next;
      }
      for(let i=0;i<w.length;i++)p[plus+i]+=w[i];
    }
    // Both graph orders are odd. Divide off the known root z=-1 and check
    // exact divisibility and that the quotient is reciprocal.
    const top=p.at(-1);let last=0n;p=p.slice(0,-1).map(z=>last=z-last);
    assert(last===top,'not divisible by 1+z');
    const d=(p.length-1)/2;
    assert(p.every((v,i)=>v===p[2*d-i]),'not reciprocal');
    // p(z)=z^d (c[0]+sum_i c[i](z^i+z^-i)).
    return p.slice(d);
  }
  // Evaluate L(Y), Y=U/V, multiplied by V^degree. The recurrence for
  // C_i=z^i+z^-i is C_0=2, C_1=Y, C_i=Y C_(i-1)-C_(i-2).
  function evaluate(c,U,V) {
    const D=c.length-1;let p=2n,q=U,a=c[0]*V**BigInt(D);
    for(let i=1;i<=D;i++) {
      a+=c[i]*q*V**BigInt(D-i); [p,q]=[q,U*q-V*V*p];
    }
    return a;
  }
  function choose(n,k) {
    if(k>n||k<0)return 0n;
    if(k===0)return 1n;
    return BigInt(n)*choose(n-1,k-1)/BigInt(k);
  }
  function baseTaylor(c,U,V) {
    const P=[c[0]-2n*c[2],c[1]-3n*c[3],c[2],c[3]];
    return P.map((_,j)=>P.slice(j).reduce((a,b,i)=>
      a+b*choose(j+i,j)*U**BigInt(i)*V**BigInt(3-j-i),0n));
  }
  let worst=null;
  for(const rep of reps) {
    const c=polynomial(decode(rep),3,1n,4n);
    const here=evaluate(c,181n,100n), there=evaluate(c,2n,1n);
    assert(here<0n&&there>0n,`no sign witness for ${rep}`);
    if(worst===null||here>worst.here)worst={rep,here,there};
  }
  const base=baseTaylor(polynomial(Array(12).fill(0),1,1n,4n),181n,100n);
  assert(base.every(x=>x>0n),'base has no certified upper bound');
  return {S,reps,decode,polynomial,evaluate,baseTaylor,summary:{
    connected:46466,disconnected:190,reps:reps.length,base:base.map(String),
    worstRep:worst.rep,worstScaled:String(worst.here)
  }};
}
console.log(JSON.stringify(verifyLeeYang().summary,null,2));
```

# Extension: all uniform couplings and explicit nonuniform boxes

The 3-sheet theorem holds for every uniform J>0, not just J=log 2. First, if every edge parameter q_e=e^{-2J_e} is at most 1/20, Watanabe Theorem E(i) applies because K3,4 has a spanning tree of 6 edges and (1+1/20)^13<2 exactly. Second, if all q_e are at least 21/25=.840, at the uniform q=.840 all 4 coefficients of L_G(Y) about Y=0 are positive. Thus the first zero is at least π/4 and only moves away from zero when all q_e increase; Theorem B applies. Any edge q_e in a common one of the following intervals is covered. For each row [a,b,y], the certified interval is [a/1000,b/1000] and the split point is Y=y/1000000. At uniform a/1000 every base Taylor coefficient at that Y is positive, while at uniform b/1000 every connected cover orbit polynomial is negative at this Y and positive at 2. Strictly earlier cover zero follows by the intermediate value theorem and coordinatewise coupling monotonicity at both endpoints: for q_e in [a/1000,b/1000], t_H(q_e)≤t_H(uniform b/1000)<t_G(uniform a/1000)≤t_G(q_e). The intervals cover [.050,.847] and overlap the weak regime [.840,1). This proves the continuous statement even though its certificate uses finite endpoint evaluations. There are 23 intervals, 2,576 strict cover tests, plus 23 base polynomial certifications. The same result also holds for disconnected 3-sheet covers by Theorem A and minimum over connected components. Append the following code block to the earlier standalone JS file:

```js
function verifyIntervalCertificate(v, mesh) {
  function assert(ok, where){if(!ok)throw Error(where)}
  const base=Array(12).fill(0);
  assert(21n**13n<2n*20n**13n,'strong end');
  const tail=v.baseTaylor(v.polynomial(base,1,840n,1000n),0n,1n);
  assert(tail.every(c=>c>0n),'weak end');
  let right=50, tests=0;
  for(const [a,b,y] of mesh) {
    assert(a===right&&b>a,'gap in interval coverage');
    assert(v.baseTaylor(v.polynomial(base,1,BigInt(a),1000n),
                        BigInt(y),1000000n).every(x=>x>0n),'base positivity failure');
    for(const rep of v.reps) {
      const p=v.polynomial(v.decode(rep),3,BigInt(b),1000n);
      assert(v.evaluate(p,BigInt(y),1000000n)<0n&&v.evaluate(p,2n,1n)>0n,
             'cover sign failure');
      tests++;
    }
    right=b;
  }
  assert(right>=840,'no overlap with weak end');
  return {intervals:mesh.length,coverTests:tests,weakTailTaylor:tail.map(String)};
}
const mesh = [
  [
    50,
    100,
    1801982
  ],
  [
    100,
    150,
    1801548
  ],
  [
    150,
    200,
    1800192
  ],
  [
    200,
    250,
    1797037
  ],
  [
    250,
    300,
    1790675
  ],
  [
    300,
    350,
    1778971
  ],
  [
    350,
    400,
    1758916
  ],
  [
    400,
    450,
    1726557
  ],
  [
    450,
    500,
    1677016
  ],
  [
    500,
    550,
    1604588
  ],
  [
    550,
    600,
    1502872
  ],
  [
    600,
    650,
    1364907
  ],
  [
    650,
    675,
    1183280
  ],
  [
    675,
    700,
    1073675
  ],
  [
    700,
    725,
    950213
  ],
  [
    725,
    750,
    811873
  ],
  [
    750,
    775,
    657619
  ],
  [
    775,
    787,
    486395
  ],
  [
    787,
    799,
    397867
  ],
  [
    799,
    811,
    305063
  ],
  [
    811,
    823,
    207863
  ],
  [
    823,
    835,
    106146
  ],
  [
    835,
    847,
    -210
  ]
];
console.log(JSON.stringify(verifyIntervalCertificate(verifyLeeYang(), mesh),null,2));
```
