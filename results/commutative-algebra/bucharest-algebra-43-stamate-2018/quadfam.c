/* quadfam.c -- search quadratic families H_n = < A_n, A_n + d_n >,
 * a_i(n) = n^2 + b_i n + c_i (i=1,2,3), d(n) = D n + E.
 * Keep a family if H_n has exactly 6 minimal generators and is NG for n = n0..n0+K-1
 * and the type is strictly increasing on that range.  Heuristic filter only.
 * Usage: ./quadfam n0 K B C DD EE   (ranges: b in [-B,B], c in [-C,C], D in [0,DD], E in [-EE,EE])
 */
#include <stdio.h>
#include "nslib.h"
static NSR R;
static int ev(ll n, int *b, int *c, int D, int E, int *t, int *as){
  ll a[3]; for(int i=0;i<3;i++) a[i]=n*n+b[i]*n+c[i];
  ll d=D*n+E; if(d<1) return 0;
  ll g[6]={a[0],a[1],a[2],a[0]+d,a[1]+d,a[2]+d};
  if(analyse(g,6,&R)) return 0; if(R.e!=6 || !R.NG) return 0; *t=R.t; *as=R.AS; return 1;
}
int main(int argc,char**argv){
  int n0=atoi(argv[1]), K=atoi(argv[2]), P=atoi(argv[7]), B=atoi(argv[3]), C=atoi(argv[4]), DD=atoi(argv[5]), EE=atoi(argv[6]);
  long found=0;
  int b[3], c[3];
  for(b[0]=0;b[0]<=1;b[0]++) for(c[0]=-C;c[0]<=C;c[0]++)
  for(b[1]=-B;b[1]<=B;b[1]++) for(c[1]=-C;c[1]<=C;c[1]++)
  for(b[2]=b[1];b[2]<=B;b[2]++) for(c[2]=-C;c[2]<=C;c[2]++){
    if(b[2]==b[1] && c[2]<=c[1]) continue;
    for(int D=0;D<=DD;D++) for(int E=-EE;E<=EE;E++){
      int t0,as0; if(!ev(n0,b,c,D,E,&t0,&as0)) continue;
      int ok=1, tp=t0, ts[16]; ts[0]=t0;
      for(int k=1;k<K && ok;k++){ int t,as; if(!ev(n0+k*P,b,c,D,E,&t,&as)) ok=0; else { if(t<=tp) ok=0; tp=t; ts[k]=t; } }
      if(ok){ found++; printf("FAM b=%d,%d,%d c=%d,%d,%d D=%d E=%d types:",b[0],b[1],b[2],c[0],c[1],c[2],D,E); for(int k=0;k<K;k++) printf(" %d",ts[k]); printf("\n"); fflush(stdout);} }
  }
  printf("DONE found=%ld\n",found);
}
