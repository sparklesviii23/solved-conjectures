/* scale.c -- for an example p=(a1,a2,a3,d) of H=<A,A+d>, search boxes of radius R around
 * lambda*p for lambda in [l0,l1] step ls; print best NG type per lambda. Heuristic. */
#include <stdio.h>
#include "nslib.h"
static NSR R;
int main(int argc,char**argv){
  double p[4]; for(int i=0;i<4;i++) p[i]=atof(argv[1+i]); double l0=atof(argv[5]), l1=atof(argv[6]), ls=atof(argv[7]); int Rr=atoi(argv[8]);
  for(double l=l0;l<=l1+1e-9;l+=ls){
    ll c[4]; for(int i=0;i<4;i++) c[i]=(ll)(l*p[i]+0.5);
    int best=0; ll bx[4]={0};
    for(ll x0=c[0]-Rr;x0<=c[0]+Rr;x0++) for(ll x1=c[1]-Rr;x1<=c[1]+Rr;x1++) for(ll x2=c[2]-Rr;x2<=c[2]+Rr;x2++) for(ll x3=c[3]-Rr;x3<=c[3]+Rr;x3++){
      if(x3<1||x1<=x0||x2<=x1) continue;
      ll g[6]={x0,x1,x2,x0+x3,x1+x3,x2+x3};
      if(analyse(g,6,&R)) continue; if(R.e!=6||!R.NG) continue;
      if(R.t>best){best=R.t; bx[0]=x0;bx[1]=x1;bx[2]=x2;bx[3]=x3;}
    }
    printf("lambda=%.2f best=%d at %lld %lld %lld d=%lld\n",l,best,bx[0],bx[1],bx[2],bx[3]); fflush(stdout);
  }
}
