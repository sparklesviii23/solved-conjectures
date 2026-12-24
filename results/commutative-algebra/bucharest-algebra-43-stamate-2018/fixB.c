/* fixB.c -- for fixed B={b1,b2,b3} and g in [g0,g1], all d in [1, dmax*g*b1] with gcd(g,d)=1:
 * H = <gB, gB+d>; print best NG type per g with witness d. */
#include <stdio.h>
#include "nslib.h"
static NSR R;
int main(int argc,char**argv){
  ll B[3]={atoll(argv[1]),atoll(argv[2]),atoll(argv[3])}; int g0=atoi(argv[4]), g1=atoi(argv[5]); int dm=atoi(argv[6]);
  for(ll g=g0; g<=g1; g++){
    int best=0; ll bd=0; int cnt=0;
    for(ll d=1; d<=dm*g*B[0]; d++){ if(gcdll(g,d)!=1) continue;
      ll G[6]={g*B[0],g*B[1],g*B[2],g*B[0]+d,g*B[1]+d,g*B[2]+d};
      if(analyse(G,6,&R)) continue; if(R.e!=6||!R.NG) continue; cnt++;
      if(R.t>best){best=R.t; bd=d;} }
    printf("g=%lld NGcount=%d best=%d d=%lld\n",g,cnt,best,bd); fflush(stdout);
  }
}
