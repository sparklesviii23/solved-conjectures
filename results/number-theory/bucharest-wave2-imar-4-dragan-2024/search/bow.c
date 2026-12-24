/* bow.c: exact bow profile, hyperbolicity and interval thinness of a graph.
   input (stdin): n m, then m edges "a b" (0-based). Lines starting with # ignored before header.
   output: n m diam 2delta tau ; B[L] for L=1..diam where B[L] = max over u,v,w,x with
   v in I(u,w), w in I(v,x), d(v,w)=L of d(u,v)+d(v,w)+d(w,x)-d(u,x);
   mu(lam) = max_{L>lam} B[L] is the least mu such that G is (lam,mu)-bow.
   flags: argv[1] = "nodelta" skips the O(n^4) delta and tau. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n,m; static int *D; static int *adjs,*adjo,*deg;
#define d(a,b) D[(a)*n+(b)]
int main(int argc,char**argv){
  int skip = (argc>1 && !strcmp(argv[1],"nodelta"));
  if(scanf("%d %d",&n,&m)!=2) return 1;
  int *ea=malloc(sizeof(int)*m),*eb=malloc(sizeof(int)*m); deg=calloc(n,sizeof(int));
  for(int i=0;i<m;i++){ if(scanf("%d %d",&ea[i],&eb[i])!=2) return 1; deg[ea[i]]++; deg[eb[i]]++; }
  adjo=malloc(sizeof(int)*(n+1)); adjo[0]=0; for(int i=0;i<n;i++) adjo[i+1]=adjo[i]+deg[i];
  adjs=malloc(sizeof(int)*2*m); int *fill=calloc(n,sizeof(int));
  for(int i=0;i<m;i++){ adjs[adjo[ea[i]]+fill[ea[i]]++]=eb[i]; adjs[adjo[eb[i]]+fill[eb[i]]++]=ea[i]; }
  D=malloc(sizeof(int)*(size_t)n*n); int *q=malloc(sizeof(int)*n);
  for(int s=0;s<n;s++){ for(int i=0;i<n;i++) d(s,i)=-1; d(s,s)=0; int h=0,t=0; q[t++]=s;
    while(h<t){int u=q[h++]; for(int k=adjo[u];k<adjo[u+1];k++){int v=adjs[k]; if(d(s,v)<0){d(s,v)=d(s,u)+1;q[t++]=v;}}}
    if(t<n){ printf("disconnected\n"); return 1; } }
  int diam=0; for(int i=0;i<n*n;i++) if(D[i]>diam) diam=D[i];
  int *B=calloc(diam+2,sizeof(int)); int *U=malloc(sizeof(int)*n),*X=malloc(sizeof(int)*n);
  for(int v=0;v<n;v++) for(int w=0;w<n;w++){ int L=d(v,w); if(L<1) continue;
    int nu=0,nx=0; for(int u=0;u<n;u++) if(d(u,w)==d(u,v)+L) U[nu++]=u;
    for(int x=0;x<n;x++) if(d(v,x)==L+d(w,x)) X[nx++]=x;
    int best=B[L];
    for(int a=0;a<nu;a++){ int u=U[a]; int *Du=&D[u*n]; int base=d(u,v)+L;
      for(int b=0;b<nx;b++){ int x=X[b]; int df=base+d(w,x)-Du[x]; if(df>best) best=df; } }
    B[L]=best; }
  int dl2=-1,tau=-1;
  if(!skip){ dl2=0;
    for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++){ int ab=d(a,b),ac=d(a,c),bc=d(b,c);
      for(int e=c+1;e<n;e++){ int s1=ab+d(c,e),s2=ac+d(b,e),s3=d(a,e)+bc,t;
        if(s1<s2){t=s1;s1=s2;s2=t;} if(s2<s3){t=s2;s2=s3;s3=t;} if(s1<s2){t=s1;s1=s2;s2=t;}
        if(s1-s2>dl2) dl2=s1-s2; } }
    tau=0; int *S=malloc(sizeof(int)*n);
    for(int u=0;u<n;u++)for(int v=u+1;v<n;v++){ int L=d(u,v); int ns=0;
      for(int x=0;x<n;x++) if(d(u,x)+d(x,v)==L) S[ns++]=x;
      for(int a=0;a<ns;a++)for(int b=a+1;b<ns;b++) if(d(u,S[a])==d(u,S[b]) && d(S[a],S[b])>tau) tau=d(S[a],S[b]); } }
  printf("n=%d m=%d diam=%d 2delta=%d tau=%d B:",n,m,diam,dl2,tau);
  for(int L=1;L<=diam;L++) printf(" %d",B[L]); printf(" | mu(lam):");
  for(int lam=0;lam<diam;lam++){ int mx=0; for(int L=lam+1;L<=diam;L++) if(B[L]>mx) mx=B[L]; printf(" %d",mx);} printf("\n");
  return 0; }
