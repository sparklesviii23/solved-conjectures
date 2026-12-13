if(G==="B"&&T===6){
 for(let n=10;n<=12;n++){
  let tested=0;
  vec(n,x=>{if(sh(x)<=8)return;tested++;requireOK(can(simple(x,1,7),4));});
  log("lateral test",n,tested);
 }
}
