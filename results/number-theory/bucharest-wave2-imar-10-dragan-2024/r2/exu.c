/* exu.c: exhaustive check, all connected graphs with n = 8 or 9 vertices (labelling scheme of ../search/ex9.c),
   of the slice-excess profile.  For u,v, x in I(u,v), w: a=d(u,w)-d(u,x), b=d(v,w)-d(v,x), E=d(x,w)-max(a,b).
   Counts graphs violating
     (K)  E <= alpha+1 when a<=0 or b<=0           (Corollary 2 of proof_r2.md: must never fail)
     (R)  E <= alpha+1 for all w                     (statement R_i, implied by the conjecture)
     (U)  E <= alpha   when a != b                   (refined empirical conjecture U of proof_r2.md) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned short u16;
static int n; static u16 adj[16]; static int D[16][16];
static int apsp(void){ for(int s=0;s<n;s++){ u16 seen=1u<<s, fr=1u<<s; int dist=0; for(int j=0;j<n;j++) D[s][j]=-1; D[s][s]=0;
   while(fr){ u16 nf=0; for(int j=0;j<n;j++) if(fr>>j&1) nf|=adj[j]; nf&=~seen; dist++; for(int j=0;j<n;j++) if(nf>>j&1) D[s][j]=dist; seen|=nf; fr=nf; }
   if(seen!=(u16)((1u<<n)-1)) return 0; } return 1; }
static int alpha(void){ int best=0; for(int v=0;v<n;v++) for(int w=0;w<n;w++) if(adj[v]>>w&1) for(int u=0;u<n;u++) if(D[u][w]==D[u][v]+1) for(int x=0;x<n;x++) if(D[v][x]==D[w][x]+1){
   int df=D[u][v]+1+D[w][x]-D[u][x]; if(df>best) best=df;} return best; }
static long tested=0, badK=0, badR=0, badU=0, tightU[3];
static void pr(const char*t){ printf("%s n=%d edges:",t,n); for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(adj[i]>>j&1) printf(" %d-%d",i,j); printf("\n"); fflush(stdout);}
static void test(void){ if(!apsp()) return; tested++; int al=alpha(); int mK=-99,mR=-99,mU=-99;
  for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){int Dd=D[u][v]; for(int x=0;x<n;x++){ if(D[u][x]+D[x][v]!=Dd) continue; int p=D[u][x],q=D[v][x];
     for(int w=0;w<n;w++){ int a=D[u][w]-p,b=D[v][w]-q; int m=a>b?a:b; int E=D[x][w]-m; if(E>mR)mR=E; if((a<=0||b<=0)&&E>mK)mK=E; if(a!=b&&E>mU)mU=E; }}}
  if(mK>al+1){badK++; if(badK<=3) pr("BAD_K");}
  if(mR>al+1){badR++; if(badR<=3) pr("BAD_R");}
  if(mU>al){badU++; if(badU<=3) pr("BAD_U");}
  if(mU==al) tightU[al<2?al:2]++; }
int main(int argc,char**argv){ int N=atoi(argv[1]); int eu[28],ev[28],k=0; for(int i=0;i<8;i++)for(int j=i+1;j<8;j++){eu[k]=i;ev[k]=j;k++;}
  for(long m=0;m<(1L<<28);m++){ u16 a[8]={0}; for(int e=0;e<28;e++) if(m>>e&1){a[eu[e]]|=1u<<ev[e]; a[ev[e]]|=1u<<eu[e];}
    int dg[8],ok=1; for(int i=0;i<8;i++){ dg[i]=__builtin_popcount(a[i]); if(i&&dg[i]>dg[i-1]){ok=0;break;} } if(!ok) continue;
    if(N==8){ n=8; memcpy(adj,a,sizeof a); test(); continue; }
    n=9; for(int s=1;s<256;s++){ int c=__builtin_popcount(s); int good=1; for(int j=0;j<8;j++) if(dg[j]+(s>>j&1)<c){good=0;break;} if(!good) continue;
      for(int j=0;j<8;j++) adj[j]=a[j]|((s>>j&1)?(1u<<8):0); adj[8]=(u16)s; test(); } }
  printf("n=%d tested=%ld violations: K=%ld R=%ld U=%ld ; graphs with unbalanced E = alpha (alpha=0,1,>=2): %ld %ld %ld\n",N,tested,badK,badR,badU,tightU[0],tightU[1],tightU[2]); return 0; }
