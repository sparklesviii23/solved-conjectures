/* corner.c: annealing for a counterexample built around the balanced corner of Proposition 4.
   usage: corner seed n I p q m moves [X=2]; target d(x,w)>=m+I+X (X=1: tight control run)
   Fixed vertices u=0, v=1, x=2, w=3. Frame: d(u,v)=p+q, d(u,x)=p, d(v,x)=q, d(u,w)<=p+m, d(v,w)<=q+m,
   d(x,w)>=m+I+2 (so E>=I+2 and 2delta>=I+2).  Cost = 20*(frame violation) + #(edge,u',x') with
   alpha-defect > I.  Cost 0 is a counterexample to 2delta<=alpha+1 (printed as CE with its edges). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define NM 40
static int n,I,P,Q,M,X=2; static long FW=20; static int frameok; static unsigned long long adj[NM]; static int D[NM][NM];
static unsigned long long rs=88172645463325252ULL; static unsigned long long rnd(void){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static int apsp(void){for(int s=0;s<n;s++){int q[NM],h=0,t=0;for(int i=0;i<n;i++)D[s][i]=-1;D[s][s]=0;q[t++]=s;
 while(h<t){int u=q[h++];unsigned long long b=adj[u];while(b){int v=__builtin_ctzll(b);b&=b-1;if(D[s][v]<0){D[s][v]=D[s][u]+1;q[t++]=v;}}} if(t<n)return 0;}return 1;}
static long cost(void){ if(!apsp()) return 1000000; long c=0; long f=0; int u=0,v=1,x=2,w=3;
 f+=abs(D[u][v]-P-Q)+abs(D[u][x]-P)+abs(D[v][x]-Q); if(D[u][w]>P+M)f+=D[u][w]-P-M; if(D[v][w]>Q+M)f+=D[v][w]-Q-M;
 if(D[x][w]<M+I+X)f+=M+I+X-D[x][w]; frameok=(f==0); c+=FW*f;
 for(int a=0;a<n;a++){unsigned long long b=adj[a];while(b){int e=__builtin_ctzll(b);b&=b-1; /* edge a->e */
   for(int s=0;s<n;s++) if(D[s][e]==D[s][a]+1) for(int t=0;t<n;t++) if(D[a][t]==D[e][t]+1){int df=D[s][a]+1+D[e][t]-D[s][t]; if(df>I)c+=df-I;}}}
 return c;}
int main(int argc,char**argv){ if(argc<8)return 1; rs^=atoll(argv[1])*2654435761ULL; n=atoi(argv[2]);I=atoi(argv[3]);P=atoi(argv[4]);Q=atoi(argv[5]);M=atoi(argv[6]); long moves=atol(argv[7]); if(argc>8)X=atoi(argv[8]); if(argc>9)FW=atol(argv[9]);
 for(int i=0;i<n;i++)adj[i]=0; /* start: random connected graph with ~2.5n edges */
 for(int i=1;i<n;i++){int j=rnd()%i;adj[i]|=1ULL<<j;adj[j]|=1ULL<<i;} for(int k=0;k<n;k++){int a=rnd()%n,b=rnd()%n;if(a!=b){adj[a]|=1ULL<<b;adj[b]|=1ULL<<a;}}
 long c=cost(),best=c,bestF=-1; double T=3.0;
 for(long it=0;it<moves;it++){ T=3.0*pow(0.02/3.0,(double)it/moves); int a=rnd()%n,b=rnd()%n; if(a==b)continue;
   adj[a]^=1ULL<<b;adj[b]^=1ULL<<a; long c2=cost();
   if(c2<=c || exp((c-c2)/T)>(rnd()%1000000)/1e6){c=c2; if(c<best){best=c;} if(frameok&&(bestF<0||c<bestF))bestF=c;
     if(c==0){printf("%s n=%d I=%d p=%d q=%d m=%d edges:",X>=2?"CE":"TIGHT",n,I,P,Q,M);for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)if(adj[i]>>j&1)printf(" %d-%d",i,j);printf("\n");fflush(stdout);return 0;}}
   else {adj[a]^=1ULL<<b;adj[b]^=1ULL<<a;} }
 printf("done seed=%s n=%d I=%d p=%d q=%d m=%d X=%d best_cost=%ld min_alpha_violation_with_frame=%ld\n",argv[1],n,I,P,Q,M,X,best,bestF); return 0;}
