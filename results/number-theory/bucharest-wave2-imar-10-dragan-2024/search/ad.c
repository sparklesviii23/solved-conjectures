/* ad.c: exact alpha (least i with alpha_i-metric) and 2*delta (four-point, beta_{2delta}) for graphs.
   Input (stdin): repeated blocks "name n m" followed by m edges "a b" (0-based).
   Output: name n m alpha twodelta excess(=twodelta-alpha-1) [witness if excess>0 or -v]. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n,m; static int *D; static int *adjl,*adjs,*deg; static int *E1,*E2;
#define d(a,b) D[(a)*n+(b)]
static void apsp(void){ int *q=malloc(n*sizeof(int));
  for(int s=0;s<n;s++){ for(int i=0;i<n;i++) d(s,i)=-1; d(s,s)=0; int h=0,t=0; q[t++]=s;
    while(h<t){int u=q[h++]; for(int k=adjs[u];k<adjs[u]+deg[u];k++){int v=adjl[k]; if(d(s,v)<0){d(s,v)=d(s,u)+1;q[t++]=v;}}}}
  free(q);}
static int wa[4];
static int alpha(void){ int best=0; int *U=malloc(n*sizeof(int)),*X=malloc(n*sizeof(int));
  for(int e=0;e<2*m;e++){ int v= e<m?E1[e]:E2[e-m], w= e<m?E2[e]:E1[e-m]; int nu=0,nx=0;
    for(int u=0;u<n;u++) if(d(u,w)==d(u,v)+1) U[nu++]=u;
    for(int x=0;x<n;x++) if(d(v,x)==d(w,x)+1) X[nx++]=x;
    for(int a=0;a<nu;a++){int u=U[a]; int base=d(u,v)+1; int *Du=&D[u*n];
      for(int b=0;b<nx;b++){int x=X[b]; int def=base+d(w,x)-Du[x]; if(def>best){best=def;wa[0]=u;wa[1]=v;wa[2]=w;wa[3]=x;}}}}
  free(U);free(X); return best;}
typedef struct{int a,b,dd;} P;
static int cmpP(const void*x,const void*y){return ((P*)y)->dd-((P*)x)->dd;}
static int wd[4];
static int hyp2(void){ long np=(long)n*(n-1)/2; P*p=malloc(np*sizeof(P)); long k=0;
  for(int a=0;a<n;a++)for(int b=a+1;b<n;b++){p[k].a=a;p[k].b=b;p[k].dd=d(a,b);k++;}
  qsort(p,np,sizeof(P),cmpP); int best=0;
  for(long i=0;i<np;i++){ if(2*p[i].dd<=best) break; int a=p[i].a,b=p[i].b,dab=p[i].dd;
    for(long j=0;j<i;j++){ int c=p[j].a,e=p[j].b; if(c==a||c==b||e==a||e==b) continue;
      int s1=dab+p[j].dd, s2=d(a,c)+d(b,e), s3=d(a,e)+d(b,c); int mx=s2>s3?s2:s3;
      if(s1-mx>best){best=s1-mx;wd[0]=a;wd[1]=b;wd[2]=c;wd[3]=e;} } }
  free(p); return best;}
int main(int argc,char**argv){ int verbose=argc>1; char name[256];
  while(scanf("%255s %d %d",name,&n,&m)==3){ E1=malloc(m*sizeof(int));E2=malloc(m*sizeof(int)); deg=calloc(n,sizeof(int));
    for(int e=0;e<m;e++){ if(scanf("%d %d",&E1[e],&E2[e])!=2) return 1; deg[E1[e]]++;deg[E2[e]]++;}
    adjs=malloc(n*sizeof(int)); adjl=malloc(2*m*sizeof(int)); int s=0; for(int i=0;i<n;i++){adjs[i]=s;s+=deg[i];deg[i]=0;}
    for(int e=0;e<m;e++){int a=E1[e],b=E2[e]; adjl[adjs[a]+deg[a]++]=b; adjl[adjs[b]+deg[b]++]=a;}
    D=malloc((long)n*n*sizeof(int)); apsp(); int conn=1; for(int i=0;i<n;i++) if(d(0,i)<0) conn=0;
    if(!conn){ printf("%s %d %d disconnected\n",name,n,m); }
    else { int a=alpha(), h=hyp2(); printf("%s %d %d alpha=%d 2delta=%d excess=%d",name,n,m,a,h,h-a-1);
      if(verbose||h-a-1>0) printf(" awit=%d,%d,%d,%d dwit=%d,%d,%d,%d",wa[0],wa[1],wa[2],wa[3],wd[0],wd[1],wd[2],wd[3]);
      printf("\n"); }
    free(E1);free(E2);free(deg);free(adjs);free(adjl);free(D); fflush(stdout);}
  return 0;}
