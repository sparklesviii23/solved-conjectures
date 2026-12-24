/* addpair.c -- H = < L, c, c+d > for c in (m, cmax*m], d in [1, m]; report best NG type by e. */
#include <stdio.h>
#include "nslib.h"
static NSR R;
int main(int argc,char**argv){
  int cm=atoi(argv[1]); int k=argc-2; ll L[64]; for(int i=0;i<k;i++) L[i]=atoll(argv[2+i]);
  analyse(L,k,&R); ll m=R.m; printf("base m=%lld F=%lld t=%d\n",m,R.F,R.t);
  int best[64]={0}; ll bc[64],bd[64];
  for(ll c=m+1;c<=cm*m;c++) for(ll d=1;d<=m;d++){
    ll g[64]; memcpy(g,L,sizeof(ll)*k); g[k]=c; g[k+1]=c+d;
    if(analyse(g,k+2,&R)) continue; if(!R.NG) continue;
    if(R.t>best[R.e]){best[R.e]=R.t; bc[R.e]=c; bd[R.e]=d;}
  }
  for(int e=0;e<64;e++) if(best[e]) printf("e=%d best=%d c=%lld d=%lld\n",e,best[e],bc[e],bd[e]);
}
