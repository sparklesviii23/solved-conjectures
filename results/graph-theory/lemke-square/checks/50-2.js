if(G==="B"&&T===6){
 for(let d=2;d<=13;d++){
  const w=Math.ceil((16-d)/2);
  if(M[w]<=d)continue;
  requireOK(M[w]===d+1);
  let fixed=0;
  vec(d,P=>{
   if(need(P)<=w)return;
   fixed++;
   requireOK(P.some((a,i)=>a>0&&need(simple(simple(P,i,-1),5))<=w));
  });
  log("all-odd redirect: d, w, M(w), fixes",d,w,M[w],fixed);
 }
}

