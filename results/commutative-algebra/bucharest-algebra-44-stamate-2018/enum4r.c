/* enum4.c -- all 4-generated numerical semigroups H=<n1<n2<n3<n4> with n4 <= N
 * (minimally generated, gcd 1). Classify: SY (t=1), AS non-SY, NG non-AS, other.
 * Print counts by class, type and Betti sequence; print every NG non-AS one (if argv[2]).
 * Usage: ./enum4r LO N [print]  (only n4 in [LO,N]) */
#include <stdio.h>
#include "betti4.h"
int main(int argc,char**argv){
  int N=atoi(argv[2]); int LO=atoi(argv[1]); int pr=argc>3?atoi(argv[3]):0;
  static NSR R; long cntc[4][8]; memset(cntc,0,sizeof cntc);
  static long bt[4][8][40][40]; memset(bt,0,sizeof bt); /* class,t,b1,b2 */
  long tot=0;
  for(ll a=4;a<=N;a++) for(ll b=a+1;b<=N;b++) for(ll c=b+1;c<=N;c++){
    ll d0=gcdll(a,gcdll(b,c));
    for(ll d=(c+1>LO?c+1:LO);d<=N;d++){
      if(gcdll(d0,d)!=1) continue;
      ll g[4]={a,b,c,d};
      /* quick minimality: c not in <a,b>, d not in <a,b,c> checked after analyse */
      if(analyse(g,4,&R)) continue;
      if(R.e!=4) continue;
      tot++;
      int cls = R.t==1?0 : R.AS?1 : R.NG?2 : 3;
      cntc[cls][R.t<8?R.t:7]++;
      if(cls<=2){
        ll B[4]; betti4(&R,B,NULL,NULL);
        if(B[3]!=R.t) printf("TYPEMISMATCH %lld %lld %lld %lld\n",a,b,c,d);
        if(B[1]<40&&B[2]<40) bt[cls][R.t][B[1]][B[2]]++;
        if((cls==2 && pr) || (cls==1 && pr==2)){
          printf("%s %lld %lld %lld %lld F=%lld g=%lld t=%d PF=",cls==2?"NG":"AS",a,b,c,d,R.F,R.genus,R.t);
          for(int i=0;i<R.t;i++) printf("%lld%s",R.pf[i],i<R.t-1?",":"");
          printf(" B=1,%lld,%lld,%lld\n",B[1],B[2],B[3]);
        }
      }
    }
  }
  const char*cn[4]={"SY","AS-nonSY","NG-nonAS","notNG"};
  printf("TOTAL 4-generated with %d<=n4<=%d: %ld\n",LO,N,tot);
  for(int c=0;c<4;c++){ printf("%s:",cn[c]); for(int t=1;t<8;t++) if(cntc[c][t]) printf(" t=%d:%ld",t,cntc[c][t]); printf("\n"); }
  for(int c=0;c<3;c++) for(int t=1;t<8;t++) for(int i=0;i<40;i++) for(int j=0;j<40;j++) if(bt[c][t][i][j])
    printf("BETTI %s (1,%d,%d,%d): %ld\n",cn[c],i,j,t,bt[c][t][i][j]);
  return 0;
}
