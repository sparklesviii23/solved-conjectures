/* rside.c: for each graph print alpha and, over all u,v, x in I(u,v), w with
   a=d(u,w)-d(u,x), b=d(v,w)-d(v,x), m=max(a,b), ex=d(x,w)-m:
   one = max ex over one-sided w (min(a,b)<=0, w not in slice), two = max ex over two-sided w (a,b>=1),
   kp  = max ex over w with a==0 and b>=1 (the one-sided lemma K+), slice = max ex with a=b=0.
   One-sided lemma (proof_r2.md, Theorem 1 / Corollary 2) says one<=alpha+1 and kp<=alpha+1. */
#include <stdio.h>
#include <stdlib.h>
static int n,m,*D,*adjl,*adjs,*deg,*E1,*E2;
#define d(a,b) D[(a)*n+(b)]
static void apsp(void){int*q=malloc(n*sizeof(int));for(int s=0;s<n;s++){for(int i=0;i<n;i++)d(s,i)=-1;d(s,s)=0;int h=0,t=0;q[t++]=s;
 while(h<t){int u=q[h++];for(int k=adjs[u];k<adjs[u]+deg[u];k++){int v=adjl[k];if(d(s,v)<0){d(s,v)=d(s,u)+1;q[t++]=v;}}}}free(q);}
static int alpha(void){int best=0;int*U=malloc(n*sizeof(int)),*X=malloc(n*sizeof(int));
 for(int e=0;e<2*m;e++){int v=e<m?E1[e]:E2[e-m],w=e<m?E2[e]:E1[e-m];int nu=0,nx=0;
  for(int u=0;u<n;u++)if(d(u,w)==d(u,v)+1)U[nu++]=u; for(int x=0;x<n;x++)if(d(v,x)==d(w,x)+1)X[nx++]=x;
  for(int a=0;a<nu;a++){int u=U[a];int base=d(u,v)+1;for(int b=0;b<nx;b++){int x=X[b];int df=base+d(w,x)-d(u,x);if(df>best)best=df;}}}
 free(U);free(X);return best;}
int main(void){char name[256];
 while(scanf("%255s %d %d",name,&n,&m)==3){E1=malloc(m*sizeof(int));E2=malloc(m*sizeof(int));deg=calloc(n,sizeof(int));
  for(int e=0;e<m;e++){if(scanf("%d %d",&E1[e],&E2[e])!=2)return 1;deg[E1[e]]++;deg[E2[e]]++;}
  adjs=malloc(n*sizeof(int));adjl=malloc(2*m*sizeof(int));int s=0;for(int i=0;i<n;i++){adjs[i]=s;s+=deg[i];deg[i]=0;}
  for(int e=0;e<m;e++){int a=E1[e],b=E2[e];adjl[adjs[a]+deg[a]++]=b;adjl[adjs[b]+deg[b]++]=a;}
  D=malloc((long)n*n*sizeof(int));apsp();int conn=1;for(int i=0;i<n;i++)if(d(0,i)<0)conn=0;
  if(!conn){printf("%s disconnected\n",name);goto nx;}
  int one=-99,two=-99,kp=-99,sl=-99,bal=-99,unb=-99;
  for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){int Dd=d(u,v);
   for(int x=0;x<n;x++){if(d(u,x)+d(x,v)!=Dd)continue;int p=d(u,x),q=d(v,x);
    for(int w=0;w<n;w++){int a=d(u,w)-p,b=d(v,w)-q;int mm=a>b?a:b;int ex=d(x,w)-mm;
     if(a==0&&b==0){if(ex>sl)sl=ex;}
     else if(a<=0||b<=0){if(ex>one)one=ex; if((a==0&&b>=1)||(b==0&&a>=1)){if(ex>kp)kp=ex;}}
     else {if(ex>two)two=ex;}
     if(!(a==0&&b==0)){ if(a==b){if(ex>bal)bal=ex;} else {if(ex>unb)unb=ex;} }}}}
  printf("%s n=%d alpha=%d slice=%d one=%d kplus=%d two=%d bal=%d unb=%d\n",name,n,alpha(),sl,one,kp,two,bal,unb);
  nx: free(E1);free(E2);free(deg);free(adjs);free(adjl);free(D);fflush(stdout);}
 return 0;}
