/* rprof.c: R-profile of a graph. For every u,v, x in I(u,v), w, let
   p=d(u,x), q=d(v,x), r=max(d(u,w)-p, d(v,w)-q) (>=0), ex=d(x,w)-r.
   Prints alpha, 2delta and, for r=0..RM, phi(r)=max ex.  The conjecture implies phi(r)<=alpha+1 for all r.
   Input format as ad.c: blocks "name n m" + m edges. */
#include <stdio.h>
#include <stdlib.h>
#define RM 12
static int n,m,*D,*adjl,*adjs,*deg,*E1,*E2;
#define d(a,b) D[(a)*n+(b)]
static void apsp(void){int*q=malloc(n*sizeof(int));for(int s=0;s<n;s++){for(int i=0;i<n;i++)d(s,i)=-1;d(s,s)=0;int h=0,t=0;q[t++]=s;
 while(h<t){int u=q[h++];for(int k=adjs[u];k<adjs[u]+deg[u];k++){int v=adjl[k];if(d(s,v)<0){d(s,v)=d(s,u)+1;q[t++]=v;}}}}free(q);}
static int alpha(void){int best=0;int*U=malloc(n*sizeof(int)),*X=malloc(n*sizeof(int));
 for(int e=0;e<2*m;e++){int v=e<m?E1[e]:E2[e-m],w=e<m?E2[e]:E1[e-m];int nu=0,nx=0;
  for(int u=0;u<n;u++)if(d(u,w)==d(u,v)+1)U[nu++]=u; for(int x=0;x<n;x++)if(d(v,x)==d(w,x)+1)X[nx++]=x;
  for(int a=0;a<nu;a++){int u=U[a];int base=d(u,v)+1;for(int b=0;b<nx;b++){int x=X[b];int df=base+d(w,x)-d(u,x);if(df>best)best=df;}}}
 free(U);free(X);return best;}
static int hyp2(void){int best=0;for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++)for(int e=c+1;e<n;e++){
 int s1=d(a,b)+d(c,e),s2=d(a,c)+d(b,e),s3=d(a,e)+d(b,c),t;if(s1<s2){t=s1;s1=s2;s2=t;}if(s2<s3){t=s2;s2=s3;s3=t;}if(s1<s2){t=s1;s1=s2;s2=t;}
 if(s1-s2>best)best=s1-s2;}return best;}
int main(int argc,char**argv){char name[256];int nod=argc>1;
 while(scanf("%255s %d %d",name,&n,&m)==3){E1=malloc(m*sizeof(int));E2=malloc(m*sizeof(int));deg=calloc(n,sizeof(int));
  for(int e=0;e<m;e++){if(scanf("%d %d",&E1[e],&E2[e])!=2)return 1;deg[E1[e]]++;deg[E2[e]]++;}
  adjs=malloc(n*sizeof(int));adjl=malloc(2*m*sizeof(int));int s=0;for(int i=0;i<n;i++){adjs[i]=s;s+=deg[i];deg[i]=0;}
  for(int e=0;e<m;e++){int a=E1[e],b=E2[e];adjl[adjs[a]+deg[a]++]=b;adjl[adjs[b]+deg[b]++]=a;}
  D=malloc((long)n*n*sizeof(int));apsp();int conn=1;for(int i=0;i<n;i++)if(d(0,i)<0)conn=0;
  if(!conn){printf("%s disconnected\n",name);goto nx;}
  int phi[RM+1];for(int r=0;r<=RM;r++)phi[r]=-99;
  for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){int Dd=d(u,v);
   for(int x=0;x<n;x++){if(d(u,x)+d(x,v)!=Dd)continue;int p=d(u,x),q=d(v,x);
    for(int w=0;w<n;w++){int a=d(u,w)-p,b=d(v,w)-q;int r=a>b?a:b;if(r>RM)continue;int ex=d(x,w)-r;if(ex>phi[r])phi[r]=ex;}}}
  {int al=alpha();int h=nod?-1:hyp2();printf("%s n=%d alpha=%d 2delta=%d phi:",name,n,al,h);
   for(int r=0;r<=RM;r++){if(phi[r]==-99)break;printf(" %d",phi[r]);}printf("\n");}
  nx: free(E1);free(E2);free(deg);free(adjs);free(adjl);free(D);fflush(stdout);}
 return 0;}
