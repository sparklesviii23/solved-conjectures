// Exact Stanley length of I = (x_{B1}, x_{B2}, x_{B3}) (disjoint blocks of sizes d1,d2,d3): min number of intervals
// [F,G] partitioning P_I = {S subset [n] : S contains some block}. DFS: the minimal-cardinality uncovered set is a bottom.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n, best; static unsigned char cov[1<<16]; static int inP[1<<16]; static int order[1<<16], nord;
static int nuncov;
static int popc(int x){return __builtin_popcount(x);}
static void dfs(int used){
  if(nuncov==0){ if(used<best){best=used; fprintf(stderr,"found %d\n",best);} return; }
  if(used+1>=best) return;
  // lower bound: remaining uncovered count / max interval size... cheap bound: 1
  int S=-1; for(int i=0;i<nord;i++){ if(!cov[order[i]]){S=order[i];break;} }
  int comp=((1<<n)-1)&~S;
  // enumerate G = S | T, T subset comp, largest first
  int T=comp;
  while(1){
    int G=S|T; // check all of [S,G] uncovered
    int ok=1, sub=T;
    while(1){ if(cov[S|sub]){ok=0;break;} if(sub==0)break; sub=(sub-1)&T; }
    if(ok){
      sub=T; int c=0; while(1){ cov[S|sub]=1; c++; if(sub==0)break; sub=(sub-1)&T; }
      nuncov-=c; dfs(used+1); nuncov+=c;
      sub=T; while(1){ cov[S|sub]=0; if(sub==0)break; sub=(sub-1)&T; }
    }
    if(T==0) break; T=(T-1)&comp;
  }
}
int main(int argc,char**argv){
  int d1=atoi(argv[1]),d2=atoi(argv[2]),d3=atoi(argv[3]); best=atoi(argv[4])+1; n=d1+d2+d3;
  int b1=(1<<d1)-1, b2=((1<<d2)-1)<<d1, b3=((1<<d3)-1)<<(d1+d2);
  nuncov=0;
  for(int s=0;s<(1<<n);s++){ inP[s]=((s&b1)==b1)||((s&b2)==b2)||((s&b3)==b3); cov[s]=!inP[s]; if(inP[s]) nuncov++; }
  // order by cardinality
  nord=0; for(int k=0;k<=n;k++) for(int s=0;s<(1<<n);s++) if(popc(s)==k && inP[s]) order[nord++]=s;
  dfs(0);
  int f1=d1+d1*d2, f2=d1+d2+d3; int conj=(f1<f2?f1:f2)+1;
  printf("d=(%d,%d,%d) |P|=%d  min intervals found=%d (search cap %s)  conjectured=%d\n",d1,d2,d3,nord,best,argv[4],conj);
}
