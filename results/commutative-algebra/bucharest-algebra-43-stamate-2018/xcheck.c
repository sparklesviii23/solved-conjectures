/* xcheck.c -- cross-check nslib.h (Nari test for AS) against the definition of AS
 * and against ns.c output conventions, on random generating sets. */
#include <stdio.h>
#include "nslib.h"
static unsigned long long rs=88172645463325252ULL;
static unsigned long long rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static NSR R;
int main(int argc,char**argv){
  long N=atol(argv[1]); long tested=0, bad=0, asc=0;
  for(long it=0;it<N;it++){
    int e=3+(int)(rnd()%5); ll g[16]; ll m=5+(ll)(rnd()%40); g[0]=m;
    for(int i=1;i<e;i++) g[i]=m+1+(ll)(rnd()%(2*m));
    if(analyse(g,e,&R)) continue; tested++;
    int def=1; ll F=R.F;
    for(ll x=1;x<=F && def;x++) if(!nsin(&R,x) && !nsin(&R,F-x)){ int in=0; for(int a=0;a<R.t;a++) if(R.pf[a]==x) in=1; if(!in) def=0; }
    if(def) asc++;
    if(def!=R.AS){ bad++; if(bad<5){ printf("MISMATCH"); for(int i=0;i<e;i++) printf(" %lld",g[i]); printf("\n"); } }
  }
  printf("tested=%ld AS(def)=%ld mismatches=%ld\n",tested,asc,bad);
}
