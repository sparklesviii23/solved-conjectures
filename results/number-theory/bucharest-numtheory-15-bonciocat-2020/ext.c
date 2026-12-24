/* ext.c -- for each D(n)-triple {a,b,c} read from a file of lines "T a b c",
 * find every positive d <= Dmax, d not in {a,b,c}, with ad+n, bd+n, cd+n all squares.
 * Method: let e = max(a,b,c).  Then d = (z^2-n)/e with z^2 = n (mod e); all roots
 * z0 of z^2 = n mod e are found by a full scan of [0,e), and every z = z0 + k e with
 * (z^2-n)/e <= Dmax is tested.  Exact 128-bit square test.
 * Usage: ./ext n Dmax file
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64; typedef int64_t i64;
static int sq64[64], sq63[63], sq65[65], sq11[11];
static int issq(u128 x){
  if(!sq64[x%64]||!sq63[x%63]||!sq65[x%65]||!sq11[x%11]) return 0;
  u128 r=(u128)sqrt((double)x);
  while(r*r>x) r--; while((r+1)*(r+1)<=x) r++;
  return r*r==x;
}
int main(int argc,char**argv){
  i64 n=atoll(argv[1]); u64 Dmax=strtoull(argv[2],0,10); FILE*f=fopen(argv[3],"r");
  for(int i=0;i<64;i++) sq64[(i*i)%64]=1; for(int i=0;i<63;i++) sq63[(i*i)%63]=1;
  for(int i=0;i<65;i++) sq65[(i*i)%65]=1; for(int i=0;i<11;i++) sq11[(i*i)%11]=1;
  char tag[8]; u64 t[3]; long ntr=0, nfound=0; u64 *roots=malloc(sizeof(u64)*(1<<20));
  while(fscanf(f,"%7s %llu %llu %llu",tag,(unsigned long long*)&t[0],(unsigned long long*)&t[1],(unsigned long long*)&t[2])==4){
    ntr++;
    u64 e=t[2]; if(t[0]>e)e=t[0]; if(t[1]>e)e=t[1];
    u64 o[2]; int k=0; for(int j=0;j<3;j++) if(t[j]!=e) o[k++]=t[j];
    /* sanity: it is a triple */
    for(int i=0;i<3;i++) for(int j=i+1;j<3;j++){ i64 v=(i64)(t[i]*t[j])+n; if(v<0||!issq((u128)v)){ printf("NOT A TRIPLE %llu %llu %llu\n",(unsigned long long)t[0],(unsigned long long)t[1],(unsigned long long)t[2]); return 1; } }
    u64 nm = (u64)(((n % (i64)e) + (i64)e) % (i64)e);
    int nr=0; u64 zz=0; /* zz = z^2 mod e */
    for(u64 z=0;z<e;z++){ if(zz==nm) roots[nr++]=z; zz += 2*z+1; zz%=e; }
    u128 zmax2 = (u128)e*Dmax + (u128)(n>0?n:0);  /* z^2 <= e*Dmax + n */
    for(int r=0;r<nr;r++){
      for(u128 z=roots[r]; z*z<=zmax2; z+=e){
        i64 zn = 0; u128 z2=z*z;
        if(n>=0){ if(z2<=(u128)n) continue; }
        u128 num = (n>=0)? z2-(u128)n : z2+(u128)(-n);
        if(num==0) continue;
        u128 d = num/e; if(d==0||d>Dmax) continue;
        if(d==t[0]||d==t[1]||d==t[2]) continue;
        u128 v1=(u128)o[0]*d, v2=(u128)o[1]*d;
        if(n>=0){ v1+=n; v2+=n; } else { if(v1<(u128)(-n)||v2<(u128)(-n)) continue; v1-=(u128)(-n); v2-=(u128)(-n); }
        if(issq(v1)&&issq(v2)){ nfound++; printf("QUADRUPLE %llu %llu %llu d=%llu\n",(unsigned long long)t[0],(unsigned long long)t[1],(unsigned long long)t[2],(unsigned long long)d); }
        (void)zn;
      } }
  }
  printf("n=%lld Dmax=%llu triples=%ld quadruples=%ld\n",(long long)n,(unsigned long long)Dmax,ntr,nfound);
  return 0;
}
