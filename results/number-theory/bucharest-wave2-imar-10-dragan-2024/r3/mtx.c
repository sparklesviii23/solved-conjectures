/* mtx.c: exhaustive check over all connected graphs with n = 8 or 9 vertices (labelling scheme of ../search/ex9.c,
   as in ../r2/exu.c) of
     (MT*)  every metric triangle abc (closed intervals meet only at corners) and every corner b incident to a shortest
            side satisfies  2(a|c)_b = d(a,b)+d(b,c)-d(a,c) <= alpha+1;
     (U)    x in I(u,v), d(u,y)=d(u,x), d(v,y)=d(v,x)+1  ==>  d(x,y) <= alpha+1   (and the mirror);
     (S)    x in I(u,v), d(u,y)=d(u,x), d(v,y)>=d(v,x)+1 ==> d(x,y) <= d(v,y)-d(v,x)+alpha   (strict Theorem 1).
   Prints counts and the first few violating graphs; also the number of graphs where MT* is tight. */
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
static long tested=0, badMT=0, badU=0, badS=0, tightMT=0;
static void pr(const char*t){ printf("%s n=%d edges:",t,n); for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(adj[i]>>j&1) printf(" %d-%d",i,j); printf("\n"); fflush(stdout);}
static void test(void){ if(!apsp()) return; tested++; int al=alpha();
  static u16 Iv[16][16]; for(int a=0;a<n;a++) for(int b=0;b<n;b++){ u16 s=0; for(int z=0;z<n;z++) if(D[a][z]+D[z][b]==D[a][b]) s|=1u<<z; Iv[a][b]=s; }
  int mts=-1;
  for(int a=0;a<n;a++) for(int b=a+1;b<n;b++) for(int c=b+1;c<n;c++){
    if((Iv[a][b]&Iv[a][c])!=(1u<<a) || (Iv[b][a]&Iv[b][c])!=(1u<<b) || (Iv[c][a]&Iv[c][b])!=(1u<<c)) continue;
    int ab=D[a][b], bc=D[b][c], ac=D[a][c]; int mn=ab<bc?ab:bc; if(ac<mn) mn=ac;
    /* corner a: sides ab, ac */ if(ab==mn||ac==mn){ int g=ab+ac-bc; if(g>mts) mts=g; }
    if(ab==mn||bc==mn){ int g=ab+bc-ac; if(g>mts) mts=g; }
    if(bc==mn||ac==mn){ int g=bc+ac-ab; if(g>mts) mts=g; } }
  if(mts>al+1){ badMT++; if(badMT<=3) pr("BAD_MT"); } if(mts==al+1) tightMT++;
  int mU=-99, mS=-99;
  for(int u=0;u<n;u++) for(int v=0;v<n;v++){ if(u==v) continue; int Dd=D[u][v]; for(int x=0;x<n;x++){ if(D[u][x]+D[x][v]!=Dd) continue; int p=D[u][x],q=D[v][x];
     for(int y=0;y<n;y++){ if(D[u][y]!=p) continue; int b=D[v][y]-q; if(b<1) continue; int e=D[x][y]-b; if(e>mS) mS=e; if(b==1 && D[x][y]>mU) mU=D[x][y]; } } }
  if(mU>al+1){ badU++; if(badU<=3) pr("BAD_U"); } if(mS>al){ badS++; if(badS<=3) pr("BAD_S"); } }
int main(int argc,char**argv){ int N=atoi(argv[1]); int eu[28],ev[28],k=0; for(int i=0;i<8;i++)for(int j=i+1;j<8;j++){eu[k]=i;ev[k]=j;k++;}
  for(long m=0;m<(1L<<28);m++){ u16 a[8]={0}; for(int e=0;e<28;e++) if(m>>e&1){a[eu[e]]|=1u<<ev[e]; a[ev[e]]|=1u<<eu[e];}
    int dg[8],ok=1; for(int i=0;i<8;i++){ dg[i]=__builtin_popcount(a[i]); if(i&&dg[i]>dg[i-1]){ok=0;break;} } if(!ok) continue;
    if(N==8){ n=8; memcpy(adj,a,sizeof a); test(); continue; }
    n=9; for(int s=1;s<256;s++){ int c=__builtin_popcount(s); int good=1; for(int j=0;j<8;j++) if(dg[j]+(s>>j&1)<c){good=0;break;} if(!good) continue;
      for(int j=0;j<8;j++) adj[j]=a[j]|((s>>j&1)?(1u<<8):0); adj[8]=(u16)s; test(); } }
  printf("n=%d tested=%ld violations: MT*=%ld U=%ld S=%ld ; graphs with MT* tight (=alpha+1): %ld\n",N,tested,badMT,badU,badS,tightMT); return 0; }
