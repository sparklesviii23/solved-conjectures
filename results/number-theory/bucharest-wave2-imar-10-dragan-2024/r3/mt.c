/* mt.c: metric triangles (closed intervals meet only at the corners) in graphs (blocks 'name n m' + edges on stdin, n <= 64).
   For each graph: alpha, and over all metric triangles abc and corners a (sides L1=d(a,b) >= L2=d(a,c), opposite O=d(b,c),
   2g = L1+L2-O):  PAT = number of (triangle, corner) with 2g = alpha+2, L1 >= alpha+2, 1 <= L1-O, L2 > L1-O
   (the shape forced by a minimal counterexample to U, proof_r3.md Lemma 9);  also max 2g over corners whose opposite side
   is >= alpha+1, and the list of distinct types. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
static int n,m; static u64 adj[64]; static int d[64][64];
static void apsp(void){ for(int s=0;s<n;s++){ u64 seen=1ULL<<s,fr=seen; for(int j=0;j<n;j++) d[s][j]=-1; d[s][s]=0; int k=0;
  while(fr){ u64 nf=0; for(u64 f=fr;f;f&=f-1) nf|=adj[__builtin_ctzll(f)]; nf&=~seen; k++; for(u64 f=nf;f;f&=f-1) d[s][__builtin_ctzll(f)]=k; seen|=nf; fr=nf; } } }
static int alpha(void){ int best=0; for(int v=0;v<n;v++) for(u64 f=adj[v];f;f&=f-1){ int w=__builtin_ctzll(f);
  for(int u=0;u<n;u++) if(d[u][w]==d[u][v]+1) for(int x=0;x<n;x++) if(d[v][x]==d[w][x]+1){ int df=d[u][v]+1+d[w][x]-d[u][x]; if(df>best) best=df; } } return best; }
static u64 I0(int a,int b){ u64 s=0; for(int z=0;z<n;z++) if(d[a][z]+d[z][b]==d[a][b]) s|=1ULL<<z; return s; }
int main(void){ char name[256];
  while(scanf("%255s %d %d",name,&n,&m)==3){ memset(adj,0,sizeof adj); for(int e=0;e<m;e++){int a,b; if(scanf("%d %d",&a,&b)!=2) return 1; adj[a]|=1ULL<<b; adj[b]|=1ULL<<a;}
    apsp(); int al=alpha(); static u64 Iv[64][64]; for(int a=0;a<n;a++) for(int b=a+1;b<n;b++) Iv[a][b]=Iv[b][a]=I0(a,b);
    long pat=0, cnt=0; int mts=-1; int maxg_bigopp=-1; int maxside=0; char types[4096]=""; int nt=0; static int seen[40][40][40]; memset(seen,0,sizeof seen);
    for(int a=0;a<n;a++) for(int b=a+1;b<n;b++) for(int c=b+1;c<n;c++){
      u64 x=Iv[a][b],y=Iv[b][c],z=Iv[a][c]; if((x&z)!=(1ULL<<a)||(x&y)!=(1ULL<<b)||(y&z)!=(1ULL<<c)) continue; cnt++;
      int s[3]={d[a][b],d[b][c],d[a][c]}; int mx=s[0]>s[1]?s[0]:s[1]; if(s[2]>mx) mx=s[2]; if(mx>maxside) maxside=mx;
      /* corners: a (sides ab, ac; opp bc), b (ab, bc; opp ac), c (bc, ac; opp ab) */
      int L[3][3]={{s[0],s[2],s[1]},{s[0],s[1],s[2]},{s[1],s[2],s[0]}};
      for(int k=0;k<3;k++){ int L1=L[k][0]>L[k][1]?L[k][0]:L[k][1], L2=L[k][0]+L[k][1]-L1, O=L[k][2]; int g2=L1+L2-O;
        if(O>=al+1 && g2>maxg_bigopp) maxg_bigopp=g2;
        { int mn=s[0]<s[1]?s[0]:s[1]; if(s[2]<mn) mn=s[2]; if((L2==mn) && g2>mts) mts=g2; }
        if(g2==al+2 && L1>=al+2 && L1-O>=1 && L2>L1-O) pat++; }
      int t0=s[0],t1=s[1],t2=s[2]; /* sort */ if(t0>t1){int t=t0;t0=t1;t1=t;} if(t1>t2){int t=t1;t1=t2;t2=t;} if(t0>t1){int t=t0;t0=t1;t1=t;}
      if(t2<40 && !seen[t0][t1][t2]){ seen[t0][t1][t2]=1; if(nt<60){ char buf[32]; sprintf(buf," (%d,%d,%d)",t0,t1,t2); strcat(types,buf);} nt++; } }
    printf("%s n=%d alpha=%d metric_triangles=%ld maxside=%d PAT=%ld max2g_opp>=a+1=%d MTstar=%d types:%s\n",name,n,al,cnt,maxside,pat,maxg_bigopp,mts,types); fflush(stdout); }
  return 0; }
