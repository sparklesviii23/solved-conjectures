/* hcbow.c seed LAM MU iters nmax bip : hill-climb maximising 2delta among connected graphs that satisfy (LAM,MU)-bow.
   bip=1 keeps the graph bipartite (vertex colours fixed; only bichromatic edges). Start: path P_6.
   Prints improvements; dumps the best graph at the end (edge list). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define MX 48
static int n; static unsigned char A[MX][MX]; static int D[MX][MX], col[MX];
static unsigned long long rs=88172645463325252ULL; static unsigned long long rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static int apsp(void){ for(int s=0;s<n;s++){int q[MX],h=0,t=0; for(int i=0;i<n;i++)D[s][i]=-1; D[s][s]=0;q[t++]=s;
  while(h<t){int u=q[h++]; for(int v=0;v<n;v++) if(A[u][v]&&D[s][v]<0){D[s][v]=D[s][u]+1;q[t++]=v;}} if(t<n) return 0;} return 1;}
static int bow_ok(int lam,int mu){ int U[MX],X[MX];
  for(int v=0;v<n;v++)for(int w=0;w<n;w++){ int L=D[v][w]; if(L<=lam) continue; int nu=0,nx=0;
    for(int u=0;u<n;u++) if(D[u][w]==D[u][v]+L) U[nu++]=u;
    for(int x=0;x<n;x++) if(D[v][x]==L+D[w][x]) X[nx++]=x;
    for(int a=0;a<nu;a++){int u=U[a],base=D[u][v]+L-mu; for(int b=0;b<nx;b++){int x=X[b]; if(base+D[w][x]>D[u][x]) return 0;}}}
  return 1;}
static long cnt; static int hyp2(void){ int best=0; cnt=0;
  for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++)for(int e=c+1;e<n;e++){
    int s1=D[a][b]+D[c][e],s2=D[a][c]+D[b][e],s3=D[a][e]+D[b][c],t;
    if(s1<s2){t=s1;s1=s2;s2=t;} if(s2<s3){t=s2;s2=s3;s3=t;} if(s1<s2){t=s1;s1=s2;s2=t;}
    if(s1-s2>best){best=s1-s2;cnt=1;} else if(s1-s2==best) cnt++; }
  return best;}
static unsigned char B[MX][MX],BB[MX][MX]; static int nb,cb[MX],nbb,cbb[MX];
static void save(void){memcpy(B,A,sizeof A);nb=n;memcpy(cb,col,sizeof col);} static void restore(void){memcpy(A,B,sizeof A);n=nb;memcpy(col,cb,sizeof col);}
static void delv(int x){ for(int i=x;i<n-1;i++){ col[i]=col[i+1]; for(int j=0;j<n;j++) A[i][j]=A[i+1][j];} for(int j=x;j<n-1;j++) for(int i=0;i<n;i++) A[i][j]=A[i][j+1]; n--; for(int i=0;i<=n;i++){A[i][n]=A[n][i]=0;} }
int main(int argc,char**argv){ rs+=atoll(argv[1])*0x9E3779B97F4A7C15ULL; int lam=atoi(argv[2]),mu=atoi(argv[3]); long it=atol(argv[4]); int nmax=atoi(argv[5]); int bip=atoi(argv[6]);
  memset(A,0,sizeof A); n=6; for(int i=0;i<n;i++){col[i]=i&1; if(i+1<n)A[i][i+1]=A[i+1][i]=1;}
  apsp(); int h=hyp2(); long c=cnt; int besth=h; memcpy(BB,A,sizeof A); nbb=n;
  for(long t=0;t<it;t++){ save(); int mv=rnd()%10;
    if(mv<6){ int x=rnd()%n,y; int tries=0; do{y=rnd()%n; tries++;}while((y==x||D[x][y]>3||(bip&&col[x]==col[y]))&&tries<60); if(y==x||(bip&&col[x]==col[y])) continue; A[x][y]^=1;A[y][x]^=1; }
    else if(mv<8){ if(n>=nmax) continue; int z=rnd()%n; col[n]=1-col[z]; A[n][z]=A[z][n]=1; for(int y=0;y<n;y++) if(y!=z && D[z][y]<=2 && (!bip||col[y]!=col[n]) && rnd()%3==0){A[n][y]=A[y][n]=1;} n++; }
    else { if(n<=5) continue; delv(rnd()%n); }
    if(!apsp()||!bow_ok(lam,mu)){restore(); apsp(); continue;}
    int h2=hyp2(); long c2=cnt;
    if(h2>h || (h2==h && (c2>=c || rnd()%4==0)) || (h2==h-1 && rnd()%300==0)){ h=h2;c=c2;
      if(h>besth){besth=h; memcpy(BB,A,sizeof A); nbb=n; fprintf(stderr,"t=%ld n=%d 2delta=%d\n",t,n,h);} }
    else {restore(); apsp();} }
  int m=0; for(int i=0;i<nbb;i++)for(int j=i+1;j<nbb;j++) m+=BB[i][j];
  printf("# best lam=%d mu=%d bip=%d 2delta=%d\n%d %d\n",lam,mu,bip,besth,nbb,m); for(int i=0;i<nbb;i++)for(int j=i+1;j<nbb;j++) if(BB[i][j]) printf("%d %d\n",i,j);
  return 0;}
