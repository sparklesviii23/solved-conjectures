/* listd.c -- list all d in [1,dmax] (gcd(g,d)=1) with H=<gB,gB+d> NG with exactly 6 gens; print d,t,AS */
#include <stdio.h>
#include "nslib.h"
static NSR R;
int main(int argc,char**argv){
  ll B[3]={atoll(argv[1]),atoll(argv[2]),atoll(argv[3])}; ll g=atoll(argv[4]); ll dmax=atoll(argv[5]); int tmin=atoi(argv[6]);
  for(ll d=1; d<=dmax; d++){ if(gcdll(g,d)!=1) continue;
    ll G[6]={g*B[0],g*B[1],g*B[2],g*B[0]+d,g*B[1]+d,g*B[2]+d};
    if(analyse(G,6,&R)) continue; if(R.e!=6||!R.NG||R.t<tmin) continue;
    printf("%lld %d %d\n",d,R.t,R.AS); }
}
