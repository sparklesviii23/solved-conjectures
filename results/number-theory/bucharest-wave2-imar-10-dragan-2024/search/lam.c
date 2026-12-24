/* lam.c: projection defects onto slices. For u,v, k: S=S_k(u,v); for a: g=max(d(u,a)-k, d(v,a)-(D-k)).
   L1 = max (min_{x in S} d(a,x) - g)   [Lemma 1 gives <= i]
   L17= max (max_{x in S} d(a,x) - g)   [conjecture implies <= i+1]  Also prints alpha. */
#include <stdio.h>
#include <stdlib.h>
static int n,m,*D,*Ad;
#define d(a,b) D[(a)*n+(b)]
int main(){ char name[256];
 while(scanf("%255s %d %d",name,&n,&m)==3){ Ad=calloc(n*n,sizeof(int)); D=malloc(n*n*sizeof(int));
  for(int e=0;e<m;e++){int a,b; if(scanf("%d %d",&a,&b)!=2) return 1; Ad[a*n+b]=Ad[b*n+a]=1;}
  int *q=malloc(n*sizeof(int)); int conn=1;
  for(int s=0;s<n;s++){ for(int i=0;i<n;i++) d(s,i)=-1; d(s,s)=0; int h=0,t=0; q[t++]=s; while(h<t){int x=q[h++]; for(int y=0;y<n;y++) if(Ad[x*n+y]&&d(s,y)<0){d(s,y)=d(s,x)+1;q[t++]=y;}} if(t<n) conn=0;}
  if(!conn){printf("%s disconnected\n",name); continue;}
  int al=0; for(int v=0;v<n;v++)for(int w=0;w<n;w++) if(Ad[v*n+w]) for(int u=0;u<n;u++) if(d(u,w)==d(u,v)+1) for(int x=0;x<n;x++) if(d(v,x)==d(w,x)+1){int df=d(u,v)+1+d(w,x)-d(u,x); if(df>al) al=df;}
  int L1=0,L17=0; int *S=malloc(n*sizeof(int));
  for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){ int DD=d(u,v); for(int k=0;k<=DD;k++){ int ns=0; for(int x=0;x<n;x++) if(d(u,x)==k&&d(v,x)==DD-k) S[ns++]=x;
     for(int a=0;a<n;a++){ int g1=d(u,a)-k,g2=d(v,a)-(DD-k),g=g1>g2?g1:g2; int mn=1<<30,mx=0; for(int j=0;j<ns;j++){int z=d(a,S[j]); if(z<mn)mn=z; if(z>mx)mx=z;}
       if(mn-g>L1)L1=mn-g; if(mx-g>L17)L17=mx-g; }}}
  printf("%s n=%d alpha=%d L1=%d L17=%d\n",name,n,al,L1,L17); fflush(stdout); free(S);free(q);free(Ad);free(D);}
 return 0;}
