/* ex9.c: exhaustive test of 2*delta <= alpha+1 on all connected graphs with n = 8 or n = 9 vertices.
   Coverage argument: every graph on 9 vertices has a labelling in which vertex 8 has minimum degree and
   G-8 has a non-increasing degree sequence. We enumerate all 8-vertex labelled graphs H with
   non-increasing degrees, then all neighbourhoods N of vertex 8 with |N| <= deg_G(j) for every j.
   (For n=8 we test the graphs H themselves; every graph has a degree-sorted labelling.)
   A graph is a counterexample iff alpha <= 2delta - 2. Prints counts and any counterexample. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned short u16;
static int n; static u16 adj[16]; static int D[16][16];
static int apsp(void){ for(int s=0;s<n;s++){ u16 seen=1u<<s, fr=1u<<s; int dist=0; for(int j=0;j<n;j++) D[s][j]=-1; D[s][s]=0;
   while(fr){ u16 nf=0; for(int j=0;j<n;j++) if(fr>>j&1) nf|=adj[j]; nf&=~seen; dist++; for(int j=0;j<n;j++) if(nf>>j&1) D[s][j]=dist; seen|=nf; fr=nf; }
   if(seen!=(u16)((1u<<n)-1)) return 0; } return 1; }
static int hyp2(void){ int best=0; for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++)for(int e=c+1;e<n;e++){
  int s1=D[a][b]+D[c][e],s2=D[a][c]+D[b][e],s3=D[a][e]+D[b][c],t; if(s1<s2){t=s1;s1=s2;s2=t;} if(s2<s3){t=s2;s2=s3;s3=t;} if(s1<s2){t=s1;s1=s2;s2=t;}
  if(s1-s2>best) best=s1-s2; } return best; }
static int alpha_le(int I){ for(int v=0;v<n;v++) for(int w=0;w<n;w++) if(adj[v]>>w&1) for(int u=0;u<n;u++) if(D[u][w]==D[u][v]+1) for(int x=0;x<n;x++) if(D[v][x]==D[w][x]+1)
   if(D[u][v]+1+D[w][x]-D[u][x]>I) return 0; return 1; }
static long tested=0, ce=0, hist[20];
static void test(void){ if(!apsp()) return; tested++; int h=hyp2(); hist[h]++; if(h>=2 && alpha_le(h-2)){ ce++; if(ce<=5){ printf("COUNTEREXAMPLE n=%d 2delta=%d edges:",n,h); for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(adj[i]>>j&1) printf(" %d-%d",i,j); printf("\n"); fflush(stdout);} } }
int main(int argc,char**argv){ int N=atoi(argv[1]); int eu[28],ev[28],k=0; for(int i=0;i<8;i++)for(int j=i+1;j<8;j++){eu[k]=i;ev[k]=j;k++;}
  long nh=0;
  for(long m=0;m<(1L<<28);m++){ u16 a[8]={0}; for(int e=0;e<28;e++) if(m>>e&1){a[eu[e]]|=1u<<ev[e]; a[ev[e]]|=1u<<eu[e];}
    int dg[8],ok=1; for(int i=0;i<8;i++){ dg[i]=__builtin_popcount(a[i]); if(i&&dg[i]>dg[i-1]){ok=0;break;} } if(!ok) continue; nh++;
    if(N==8){ n=8; memcpy(adj,a,sizeof a); test(); continue; }
    n=9; for(int s=1;s<256;s++){ int c=__builtin_popcount(s); int good=1; for(int j=0;j<8;j++) if(dg[j]+(s>>j&1)<c){good=0;break;} if(!good) continue;
      for(int j=0;j<8;j++) adj[j]=a[j]|((s>>j&1)?(1u<<8):0); adj[8]=(u16)s; test(); } }
  printf("n=%d sortedH=%ld tested(connected, with repeats)=%ld counterexamples=%ld\n2delta histogram:",N,nh,tested,ce); for(int h=0;h<20;h++) if(hist[h]) printf(" %d:%ld",h,hist[h]); printf("\n"); return 0; }
