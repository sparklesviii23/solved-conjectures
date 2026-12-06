// Illustrative equilibrium replay. The limiting statements are proved in README.md.
function residuals(n, x, y) {
  const b = Math.exp(x), c = Math.exp(y), q = 1 - c*(1-y), k = n-1;
  const lp = Math.log1p(-b*(1-x)), lh = Math.log1p(-b*(1-y));
  const pk = Math.exp(k*lp), hk = Math.exp(k*lh);
  const oneMinusHn = -Math.expm1(n*lh);
  // Rearrange (18a) to avoid subtracting separately integrated large terms.
  const ordinary = q*(pPower(lp, n-2) + pk/(b*k))
    - (n*b - c*oneMinusHn)/(n*k*b*b);
  return [ordinary, hk-y*pk-oneMinusHn/(b*n), q*pk, c*oneMinusHn/(b*n)];
}
function pPower(logp, k) { return k===0 ? 1 : Math.exp(k*logp); }
function bisect(f,l,r) {
  if (!(f(l)<=0 && f(r)>=0)) throw new Error('Invalid sign bracket');
  for(let i=0;i<60;i++) {
    const m=(l+r)/2;
    if(f(m)>0) r=m; else l=m;
  }
  return (l+r)/2;
}
function equilibrium(n) {
  const Y=x=>bisect(y=>residuals(n,x,y)[1], x, 1);
  const x=bisect(x=>residuals(n,x,Y(x))[0], 0.001, 1-0.1/n), y=Y(x);
  const [u,v,bust,positive]=residuals(n,x,y);
  if (!(0<x && x<y && y<1 && Math.max(Math.abs(u),Math.abs(v))<1e-12))
    throw new Error('Equilibrium replay failed');
  return [x,y,bust,positive];
}
function main() {
  console.log('       n    en(1-x)-ln n    en(1-y)-ln n       en(y-x)       n P_adv      n P_bust');
  for(const n of [2,3,4,10,100,1000,10000,100000,1000000]) {
    const [x,y,bust,positive]=equilibrium(n), en=Math.E*n, l=Math.log(n);
    const values=[en*(1-x)-l,en*(1-y)-l,en*(y-x),n*(bust+positive),n*bust];
    console.log(String(n).padStart(8)+' '+values.map(v=>v.toFixed(8).padStart(15)).join(' '));
    if(n===1000000) {
      const expected=[1,1-Math.LN2,Math.LN2,1+1/Math.E,1/Math.E];
      if(values.some((v,i)=>Math.abs(v-expected[i])>5e-5)) throw new Error('Limit check failed');
    }
  }
}
main();
