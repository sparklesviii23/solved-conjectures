// Run with Node.js. No dependencies.
function check(k, tail) {
  const n = 4*k + (tail ? 2 : 1);
  const V = Array.from({length: n}, (_,i) => i);
  const A = V.map(() => new Set());
  function add(u,v) { A[u].add(v); A[v].add(u); }
  for (let i=0; i<k; ++i) {
    const b=4*i;
    for (const [u,v] of [[0,1],[0,3],[1,2],[1,3],[2,3]]) add(b+u,b+v);
    if (i+1<k) add(b+2,b+4);
  }
  if (tail) { add(0,4*k); add(4*k,4*k+1); }
  else for (const u of [0,1,3]) add(u,4*k);
  function bfs(r, allowed) {
    const d = V.map(() => -1), todo=[r];
    d[r]=0;
    for (const u of todo) for (const v of A[u])
      if (allowed.has(v) && d[v]<0) { d[v]=d[u]+1; todo.push(v); }
    return d;
  }
  function assert(b) { if (!b) throw Error('certificate failed'); }
  function dominates(S) { return V.every(v => S.has(v) || [...A[v]].some(u => S.has(u))); }
  const S=new Set(Array.from({length:k},(_,i)=>4*i+1));
  if (tail) S.add(4*k+1);
  const R=new Set(V.filter(v=>!S.has(v)));
  const dR=bfs([...R][0],R);
  assert(dominates(S) && [...R].every(v=>dR[v]>=0));
  const Vset=new Set(V), D=V.map(v=>bfs(v,Vset));
  assert(D.every(d=>d.every(x=>x>=0)));
  const left=new Set(V);
  for (const i of V) {
    const u=[...left].find(v=>{
      const N=[...A[v]].filter(w=>left.has(w));
      return N.every(x=>N.every(y=>x===y || A[x].has(y)));
    });
    assert(u!==undefined); left.delete(u);
  }
  let tr=0;
  for (let u=0;u<n;u++) for (let v=u+1;v<n;v++) for (let w=v+1;w<n;w++) {
    if (!A[u].has(v) && !A[u].has(w) && !A[v].has(w))
      assert(!V.some(a=>A[a].has(u)&&A[a].has(v)&&A[a].has(w)));
    tr=Math.max(tr,D[u][v]+D[u][w]+D[v][w]);
  }
  if (n<=17) for (let mask=0;mask<2**n;mask++) {
    const Q=new Set(V.filter(i=>(mask>>i)&1));
    if (Q.size<S.size) assert(!dominates(Q));
  }
  assert(tr===(tail ? 14 : 6*k-1));
  console.log((tail?'two diamonds with tail':'sharp chain')+': n='+n+', tr='+tr+', gamma_o='+S.size);
}
check(2,true);
for (const k of [1,2,3,4,10,20]) check(k,false);
