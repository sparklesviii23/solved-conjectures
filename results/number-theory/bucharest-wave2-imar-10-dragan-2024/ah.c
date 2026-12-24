#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 64
int n; int d[MX][MX]; int adjm[MX][MX];
void apsp(){ for(int s=0;s<n;s++){ int q[MX],h=0,t=0; for(int i=0;i<n;i++)d[s][i]=-1; d[s][s]=0;q[t++]=s; while(h<t){int u=q[h++]; for(int v=0;v<n;v++) if(adjm[u][v]&&d[s][v]<0){d[s][v]=d[s][u]+1;q[t++]=v;}}}}
int connected(){ for(int i=0;i<n;i++) if(d[0][i]<0) return 0; return 1;}
int alpha(){ // minimal i: over adjacent v,w, u with v in I(u,w), x with w in I(v,x): defect = d(u,v)+1+d(w,x)-d(u,x)
  int best=0;
  for(int v=0;v<n;v++)for(int w=0;w<n;w++) if(adjm[v][w])
   for(int u=0;u<n;u++) if(d[u][w]==d[u][v]+1)
    for(int x=0;x<n;x++) if(d[v][x]==1+d[w][x]){ int def=d[u][v]+1+d[w][x]-d[u][x]; if(def>best)best=def; }
  return best; }
int hyp2(){ // 2*delta: max over quadruples of (largest sum - middle sum)
  int best=0;
  for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++)for(int e=c+1;e<n;e++){
    int s1=d[a][b]+d[c][e], s2=d[a][c]+d[b][e], s3=d[a][e]+d[b][c], t;
    if(s1<s2){t=s1;s1=s2;s2=t;} if(s2<s3){t=s2;s2=s3;s3=t;} if(s1<s2){t=s1;s1=s2;s2=t;}
    if(s1-s2>best) best=s1-s2; }
  return best; }
int viol=0; long cnt=0;
void test(const char*tag){ apsp(); if(!connected()) return; cnt++; int a=alpha(), h=hyp2(); // conjecture: delta <= (a+1)/2  <=> 2delta <= a+1
  if(h>a+1){ viol++; if(viol<=5){ printf("VIOLATION %s n=%d alpha=%d 2delta=%d\n",tag,n,a,h); for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(adjm[i][j]) printf("%d-%d ",i,j); printf("\n");} } }
int main(int argc,char**argv){
  int mode=atoi(argv[1]);
  if(mode==0){ // exhaustive n
    n=atoi(argv[2]); int E=n*(n-1)/2,eu[64],ev[64],k=0; for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){eu[k]=i;ev[k]=j;k++;}
    for(long m=0;m<(1L<<E);m++){ memset(adjm,0,sizeof adjm); for(int e=0;e<E;e++) if(m>>e&1) adjm[eu[e]][ev[e]]=adjm[ev[e]][eu[e]]=1; test("exh"); }
  } else if(mode==1){ // cycles, grids, cycles with chords
    for(n=3;n<=40;n++){ memset(adjm,0,sizeof adjm); for(int i=0;i<n;i++){adjm[i][(i+1)%n]=adjm[(i+1)%n][i]=1;} test("cycle"); }
    for(int r=2;r<=7;r++)for(int c=2;c<=7;c++){ n=r*c; memset(adjm,0,sizeof adjm); for(int i=0;i<r;i++)for(int j=0;j<c;j++){int v=i*c+j; if(j+1<c){adjm[v][v+1]=adjm[v+1][v]=1;} if(i+1<r){adjm[v][v+c]=adjm[v+c][v]=1;}} test("grid"); }
  } else { // random graphs
    int N=atoi(argv[2]); double p=atof(argv[3]); long trials=atol(argv[4]); srand(12345);
    for(long t=0;t<trials;t++){ n=N; memset(adjm,0,sizeof adjm); for(int i=0;i<n;i++)for(int j=i+1;j<n;j++) if(rand()<p*RAND_MAX) adjm[i][j]=adjm[j][i]=1; test("rand"); }
  }
  printf("mode %d tested %ld graphs, violations %d\n",mode,cnt,viol);
}
