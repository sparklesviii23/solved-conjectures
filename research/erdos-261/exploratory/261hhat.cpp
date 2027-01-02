#include <cstdio>
#include <vector>
#include <complex>
#include <cmath>
using namespace std;
using C=complex<double>;
void fft(vector<C>&f){
 int n=f.size();
 for(int i=1,j=0;i<n;++i){int k=n/2;for(;k&j;k/=2)j^=k;j|=k;if(i<j)swap(f[i],f[j]);}
 for(int k=1;k<n;k*=2){
 C x=polar(1.,M_PI/k);
 for(int i=0;i<n;i+=2*k){C a=1.;for(int j=0;j<k;j++){C t=a*f[i+j+k];a*=x;f[i+j+k]=f[i+j]-t;f[i+j]+=t;}}
 }
}
int main(int argc,char**argv){
 for(int j=1;j<=atoi(argv[1]);j++){
 int N=1<<j;vector<unsigned>d(N),aux(N);vector<C> h(N);
 for(int i=1;i<N;i++)d[i]=d[i-1]+2*(i&-i)-2;
 double hmax=0,m=0;
 for(unsigned c=0;c<N;c+=2){
 fill(aux.begin(),aux.end(),0);
 for(unsigned i=0;i<N;i+=2)aux[(d[i]-c*i)&(N-1)]++;
 unsigned s=0;for(unsigned i=1;i<N;i+=2)s+=aux[(d[i]-c*i)&(N-1)];
 h[c]=2.*s/(N*(double)N);hmax=max(hmax,h[c].real()*N);m+=(s>0);
 }
 fft(h);
 double maxf=0,f2=0;int arg=0;
 for(int i=1;i<N;i+=2){f2+=norm(h[i]);if(abs(h[i])>maxf){maxf=abs(h[i]);arg=i;}}
 printf("%2d %.6g f1 %.6g max %.6g x1 %.6g xm %.6g hmax %.6g arg %d pos %.6g\n",j,f2,abs(h[1]),maxf,abs(h[1])*sqrt(N),maxf*sqrt(N),hmax,arg,m/N);fflush(stdout);
 }
}
