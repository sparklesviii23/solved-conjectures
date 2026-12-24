// exact check: cycle-lemma generator cones u K[x_G(u)] (|u| = k) are pairwise disjoint, for tight n=(k+1)(d-1)+1.
// C(u) and C(v) meet iff a = max(u,v) has supp(a-u) in G(u) and supp(a-v) in G(v).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int n,k,d; int N; unsigned char *U; unsigned *G;
int cnt=0;
void gen(int pos,int rem,unsigned char *cur){ if(pos==n-1){cur[pos]=rem; memcpy(U+(size_t)cnt*n,cur,n); cnt++; return;} for(int a=0;a<=rem;a++){cur[pos]=a; gen(pos+1,rem-a,cur);} }
unsigned good(unsigned char *w){ int c[64],S=0; for(int i=0;i<n;i++){c[i]=(d-1)*w[i]-1;S+=c[i];} unsigned g=0; int num=0;
 for(int s=0;s<n;s++){int p=0,ok=1; for(int m=0;m<n-1;m++){p+=c[(s+m)%n]; if(p<=S){ok=0;break;}} if(ok){g|=1u<<s;num++;}}
 if(num!=d){fprintf(stderr,"cycle lemma count fail\n");exit(1);} return g; }
long long binom(int a,int b){long long r=1; for(int i=1;i<=b;i++) r=r*(a-b+i)/i; return r;}
int main(int argc,char**argv){ k=atoi(argv[1]); d=atoi(argv[2]); n=(k+1)*(d-1)+1; N=binom(n+k-1,k);
 U=malloc((size_t)N*n); G=malloc(sizeof(unsigned)*N); unsigned char cur[64]; gen(0,k,cur);
 for(int i=0;i<N;i++) G[i]=good(U+(size_t)i*n);
 long long bad=0;
 for(int i=0;i<N;i++) for(int j=i+1;j<N;j++){ unsigned char *u=U+(size_t)i*n,*v=U+(size_t)j*n; int ok=1;
   for(int t=0;t<n&&ok;t++){ if(u[t]<v[t] && !(G[i]>>t&1)) ok=0; if(v[t]<u[t] && !(G[j]>>t&1)) ok=0; }
   if(ok) bad++; }
 printf("k=%d d=%d n=%d generators=%d intersecting pairs=%lld\n",k,d,n,N,bad); return 0; }
