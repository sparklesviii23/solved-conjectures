// Ratio R_p(a) = sum a_k^2/k / ( \int_0^pi |sum a_k sin kt|^p sin^{2-p} t dt )^{2/p}  (arXiv 1209.2970 (6.2)).
// Families: a_k = r^{k-1} (paper's example), dyadic blocks, and random local search maximising R_{3/2}.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define NT 200000
static double T[NT], WS[NT];
double R(const double*a,int n,double p){
  double lhs=0; for(int k=1;k<=n;k++) lhs+=a[k]*a[k]/k;
  double h=M_PI/NT, I=0;
  for(int i=0;i<NT;i++){ double t=T[i], s=0, s1=sin(t), c1=cos(t), sk=0, ck=1; // recurrence for sin kt
    for(int k=1;k<=n;k++){ double ns=sk*c1+ck*s1, nc=ck*c1-sk*s1; sk=ns; ck=nc; s+=a[k]*sk; }
    I+=pow(fabs(s),p)*pow(s1,2-p)*h; }
  return lhs/pow(I,2/p);
}
unsigned long long rs=1234567; double rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0); }
int main(){
  for(int i=0;i<NT;i++) T[i]=(i+0.5)*M_PI/NT;
  static double a[2050];
  printf("a_k=r^(k-1), n=2048:\n");
  for(double r=0.5;r<0.9995;r=1-(1-r)/4){ for(int k=1;k<=2048;k++) a[k]=pow(r,k-1);
    printf(" r=%.6f  R_1.4=%.4f  R_1.5=%.4f  R_1.6=%.4f\n",r,R(a,2048,1.4),R(a,2048,1.5),R(a,2048,1.6)); }
  // random local search, n=32
  double best=0; int n=32;
  for(int st=0;st<6;st++){ for(int k=1;k<=n;k++) a[k]=rnd()-0.5; double r=R(a,n,1.5), step=0.3;
    for(int it=0;it<600;it++){ double b[64]; for(int k=1;k<=n;k++) b[k]=a[k]; int k=1+(int)(rnd()*n); b[k]+=step*(rnd()-0.5);
      double rb=R(b,n,1.5); if(rb>r){ r=rb; for(int q=1;q<=n;q++) a[q]=b[q]; } if(it%150==149) step*=0.6; }
    printf("local search start %d: R_1.5 = %.4f\n",st,r); if(r>best) best=r; }
  printf("max R_1.5 found (n=32) = %.4f\n",best);
}
