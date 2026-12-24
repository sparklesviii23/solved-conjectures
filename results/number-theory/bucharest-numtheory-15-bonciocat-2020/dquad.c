/* dquad.c -- exhaustive search for Diophantine D(n)-triples and D(n)-quadruples
 * {a<b<c<d} of positive integers with max element <= N.
 * Definition (Bonciocat-Cipu-Mignotte, arXiv:2010.09200, Sec. 1): a set of m
 * positive integers such that the product of any two distinct elements
 * increased by n is a perfect square (0 = 0^2 counted as a square).
 *
 * Method: every pair a<b<=N with ab+n = x^2 has 0 <= x <= N (since ab+n < N^2
 * for the n used here once N >= 25).  For each x we factor x^2-n by a sieve
 * over primes p <= N+10 (roots of x^2 = n mod p by Tonelli-Shanks), the
 * cofactor left is 1 or a prime, then all divisor pairs a<b<=N of x^2-n are
 * listed.  Edges are put in CSR form and all 3- and 4-cliques are listed.
 * Also: for every triple found, the two "regular" fourth elements
 *   d = a+b+c + 2(abc +- rst)/n  (ab+n=r^2, ac+n=s^2, bc+n=t^2)
 * are tested (any size, GMP); this reaches quadruples with d far above N.
 * Triples are also counted by number of odd elements.
 * Usage: ./dquad n N [printTriplesLimit]
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <gmp.h>
typedef int64_t i64; typedef uint64_t u64; typedef uint32_t u32;

static u64 mulmod(u64 a, u64 b, u64 m){ return (unsigned __int128)a*b % m; }
static u64 powmod(u64 a, u64 e, u64 m){ u64 r=1%m; a%=m; while(e){ if(e&1) r=mulmod(r,a,m); a=mulmod(a,a,m); e>>=1;} return r; }
/* returns number of roots (0,1,2) of x^2 = a mod p, p prime */
static int sqrtmod(u64 a, u64 p, u64 *r){
  a%=p;
  if(p==2){ r[0]=a; return 1; }
  if(a==0){ r[0]=0; return 1; }
  if(powmod(a,(p-1)/2,p)!=1) return 0;
  u64 q=p-1, s=0; while(!(q&1)){q>>=1;s++;}
  u64 z=2; while(powmod(z,(p-1)/2,p)!=p-1) z++;
  u64 M=s, c=powmod(z,q,p), t=powmod(a,q,p), R=powmod(a,(q+1)/2,p);
  while(t!=1){ u64 i=0, tt=t; while(tt!=1){ tt=mulmod(tt,tt,p); i++; }
    u64 b=c; for(u64 j=0;j<M-i-1;j++) b=mulmod(b,b,p);
    M=i; c=mulmod(b,b,p); t=mulmod(t,c,p); R=mulmod(R,b,p); }
  r[0]=R; r[1]=p-R; return (r[0]==r[1])?1:2;
}

static u32 *ea, *eb; static size_t ne=0, cap=0;
static void addedge(u32 a, u32 b){ if(ne==cap){ cap=cap?2*cap:1<<20; ea=realloc(ea,cap*4); eb=realloc(eb,cap*4);} ea[ne]=a; eb[ne]=b; ne++; }

#define MAXF 20
static i64 nn; static u64 N;
static u64 divs[1<<16];
static void enum_pairs(u64 M, u64 *pp, int *ee, int nf){
  /* list divisors */
  int nd=1; divs[0]=1;
  for(int i=0;i<nf;i++){ int cur=nd; u64 pk=1; for(int e=1;e<=ee[i];e++){ pk*=pp[i]; for(int j=0;j<cur;j++) divs[nd++]=divs[j]*pk; } }
  for(int j=0;j<nd;j++){ u64 a=divs[j]; u64 b=M/a; if(a>=b) continue; if(b>N) continue; addedge((u32)a,(u32)b); }
}

static int cmpe(const void*x,const void*y){ const u64*a=x,*b=y; return (*a>*b)-(*a<*b); }

static u64 oddcnt[4]; static u64 nregint=0, nregquad=0;
static mpz_t A,B,Cc,R,S,T,P1,P2,D,W,Z;
static void regext(u64 a,u64 b,u64 c){
  mpz_set_ui(A,a); mpz_set_ui(B,b); mpz_set_ui(Cc,c);
  mpz_mul(W,A,B); if(nn>=0) mpz_add_ui(W,W,nn); else mpz_sub_ui(W,W,-nn); mpz_sqrt(R,W);
  mpz_mul(W,A,Cc); if(nn>=0) mpz_add_ui(W,W,nn); else mpz_sub_ui(W,W,-nn); mpz_sqrt(S,W);
  mpz_mul(W,B,Cc); if(nn>=0) mpz_add_ui(W,W,nn); else mpz_sub_ui(W,W,-nn); mpz_sqrt(T,W);
  mpz_mul(P1,A,B); mpz_mul(P1,P1,Cc); mpz_mul(P2,R,S); mpz_mul(P2,P2,T);
  for(int sg=-1;sg<=1;sg+=2){
    if(sg>0) mpz_add(D,P1,P2); else mpz_sub(D,P1,P2);
    mpz_mul_2exp(D,D,1);
    mpz_set_si(Z,nn); if(!mpz_divisible_p(D,Z)) continue;
    mpz_divexact(D,D,Z); mpz_add(D,D,A); mpz_add(D,D,B); mpz_add(D,D,Cc);
    if(mpz_sgn(D)<=0) continue;
    if(!mpz_cmp(D,A)||!mpz_cmp(D,B)||!mpz_cmp(D,Cc)) continue;
    nregint++;
    int ok=1; mpz_t *E[3]={&A,&B,&Cc};
    for(int j=0;j<3&&ok;j++){ mpz_mul(W,*E[j],D); if(nn>=0) mpz_add_ui(W,W,nn); else mpz_sub_ui(W,W,-nn); if(!mpz_perfect_square_p(W)) ok=0; }
    if(ok){ nregquad++; gmp_printf("REGULAR-QUADRUPLE %llu %llu %llu %Zd\n",(unsigned long long)a,(unsigned long long)b,(unsigned long long)c,D); }
  }
}

int main(int argc,char**argv){
  mpz_inits(A,B,Cc,R,S,T,P1,P2,D,W,Z,NULL);
  nn=atoll(argv[1]); N=strtoull(argv[2],0,10); long plim = argc>3? atol(argv[3]):0;
  u64 X=N; u64 P=N+10;
  char *comp=calloc(P+1,1); u32 *pr=malloc(sizeof(u32)*(P/2+10)); int np=0;
  for(u64 i=2;i<=P;i++){ if(!comp[i]){ pr[np++]=i; for(u64 j=i*i;j<=P;j+=i) comp[j]=1; } }
  free(comp);
  /* roots */
  u32 *root=malloc(sizeof(u32)*2*np); int *nr=malloc(sizeof(int)*np);
  for(int i=0;i<np;i++){ u64 p=pr[i]; i64 a=nn% (i64)p; if(a<0)a+=p; u64 r[2]; nr[i]=sqrtmod((u64)a,p,r); root[2*i]=r[0]; root[2*i+1]=(nr[i]>1)?r[1]:0; }
  u64 x0 = 0; while((i64)(x0*x0) - nn <= 0) x0++;   /* need ab = x^2-n >= 1*2 */
  if(nn<0) x0=0;  /* x=0 allowed when -n = ab */
  const u64 L=1<<16;
  u64 *rem=malloc(8*L); u64 (*fp)[MAXF]=malloc(sizeof(u64)*MAXF*L); int (*fe)[MAXF]=malloc(sizeof(int)*MAXF*L); int *nf=malloc(sizeof(int)*L);
  for(u64 lo=x0; lo<=X; lo+=L){
    u64 hi=lo+L-1; if(hi>X) hi=X; u64 len=hi-lo+1;
    for(u64 k=0;k<len;k++){ u64 x=lo+k; rem[k]=(u64)((i64)(x*x)-nn); nf[k]=0; }
    for(int i=0;i<np;i++){ u64 p=pr[i];
      for(int j=0;j<nr[i];j++){ u64 r=root[2*i+j]; u64 st=lo + ((r + p - lo%p)%p);
        for(u64 x=st;x<=hi;x+=p){ u64 k=x-lo; if(rem[k]==0) continue; int e=0; while(rem[k]%p==0){ rem[k]/=p; e++; } if(e){ fp[k][nf[k]]=p; fe[k][nf[k]]=e; nf[k]++; } } } }
    for(u64 k=0;k<len;k++){ u64 x=lo+k; u64 M=(u64)((i64)(x*x)-nn); if(M<2) continue;
      if(rem[k]>1){ fp[k][nf[k]]=rem[k]; fe[k][nf[k]]=1; nf[k]++; }
      enum_pairs(M,fp[k],fe[k],nf[k]); }
  }
  /* CSR */
  u64 *key=malloc(8*ne); for(size_t i=0;i<ne;i++) key[i]=((u64)ea[i]<<32)|eb[i];
  qsort(key,ne,8,cmpe);
  size_t *off=calloc(N+2,sizeof(size_t)); u32 *adj=malloc(4*ne);
  for(size_t i=0;i<ne;i++){ off[(key[i]>>32)+1]++; adj[i]=(u32)key[i]; }
  for(u64 a=1;a<=N+1;a++) off[a]+=off[a-1];
  free(key);
  printf("n=%lld N=%llu pairs=%zu\n",(long long)nn,(unsigned long long)N,ne);
  /* cliques */
  u32 *C=malloc(4*1000000); u64 ntri=0, nquad=0; long printed=0;
  for(u64 a=1;a<=N;a++){
    for(size_t i=off[a];i<off[a+1];i++){ u32 b=adj[i];
      /* intersect adj(a) (after b) with adj(b) */
      size_t p=i+1, q=off[b], nc=0;
      while(p<off[a+1] && q<off[b+1]){ if(adj[p]<adj[q]) p++; else if(adj[p]>adj[q]) q++; else { C[nc++]=adj[p]; p++; q++; } }
      ntri+=nc;
      for(size_t s=0;s<nc;s++){ if(printed<plim){ printf("T %llu %u %u\n",(unsigned long long)a,b,C[s]); printed++; }
        u32 c=C[s];
        oddcnt[(a&1)+(b&1)+(c&1)]++;
        regext(a,b,c);
        for(size_t t=s+1;t<nc;t++){ u32 d=C[t];
          /* is d in adj(c)? binary search */
          size_t L2=off[c], R2=off[c+1];
          while(L2<R2){ size_t m=(L2+R2)/2; if(adj[m]<d) L2=m+1; else R2=m; }
          if(L2<off[c+1] && adj[L2]==d){ nquad++; printf("QUADRUPLE %llu %u %u %u\n",(unsigned long long)a,b,c,d); }
        } }
    } }
  printf("triples by number of odd elements: 0:%llu 1:%llu 2:%llu 3:%llu\n",(unsigned long long)oddcnt[0],(unsigned long long)oddcnt[1],(unsigned long long)oddcnt[2],(unsigned long long)oddcnt[3]);
  printf("regular extensions: integral positive new d=%llu, giving quadruples=%llu\n",(unsigned long long)nregint,(unsigned long long)nregquad);
  printf("triples=%llu quadruples=%llu\n",(unsigned long long)ntri,(unsigned long long)nquad);
  return 0;
}
