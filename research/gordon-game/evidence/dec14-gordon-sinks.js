function direct(p,mask){
 let all=(1<<p)-2, memo=new Map();
 function win(D,Y,s,d=0){
  // Conventional absolute endpoint s. Y are unvisited absolute destinations. d is White's last increment on Black turns, 0 on White turns.
  let key=D*2**p+Y;
  if (!d && memo.has(key))return memo.get(key);
  let any=false,can=false;
  for(let i=1;i<p;i++){
   let u=(s+i)%p;
   if(!(D>>i&1) || !(Y>>u&1))continue;
   any=true;
   let D1=D^1<<i,Y1=Y^1<<u;
   if(!d){
    if(win(D1,Y1,u,i)===0){can=true;break;}
   }else{
    let after=win(D1,Y1,u);
    if(after===0){can=true;break;}
    if(after===2){
      let oldD=D|1<<d,oldY=Y|1<<s,k=0;
      for(let j=1;j<p;j++)if((oldD>>j&1)&&(oldY>>((u+j)%p)&1)){
       if(j===d)k|=1;else if(j===i)k|=2;else if(j===p-i)k|=4;else throw 1;
      }
      if(mask>>k&1){can=true;break;}
    }
   }
  }
  let v=can?1:(!any&&!d?2:0);
  if(!d)memo.set(key,v);
  return v;
 }
 return [mask,win(all^2,all^2,1,1),memo.size];
}

for(let m of [127,223,247,254,253,251,239,191,95,119,215]) {
 let a=direct(17,m);
 if (Boolean(a[1])!==[127,223,247].includes(m)) throw Error(JSON.stringify(a));
 console.log(a);
}
