#include <algorithm>
#include <array>
#include <iostream>
#include <fstream>
#include <cassert>
#include <stdexcept>
#include <limits>
#include <vector>
#include <cstdint>
using namespace std;
using num=int64_t;
const num S=1000000000;
const num U=S/1000;
struct Band{num d,p,k,r,b;};
vector<Band> bands;
int64_t nodes=0;
// These tests are live even in builds with assertions disabled.
num rounded(__int128 a,num b,bool ceiling){
 if(a<0 || b<=0)throw runtime_error("unsigned bound required");
 const __int128 z=(a+(ceiling?b-1:0))/b;
 if(z>numeric_limits<num>::max())throw overflow_error("bound too large");
 return static_cast<num>(z);
}
num down(num a,num b){return rounded((__int128)a*b,S,false);}
num up(num a,num b){return rounded((__int128)a*b,S,true);}
num under(num a,num b){return rounded((__int128)a*S,b,false);}
num over(num a,num b){return rounded((__int128)a*S,b,true);}
num sq(num a){return down(a,a);}
num sqh(num a){return up(a,a);}
struct Cell{
 array<num,6> l,h;
};
bool hits2(num d,num k,num x,num y,num l,num m){
 num p=up(x,y);
 for(Band b:bands) if(d>=b.d && k<=b.k && p<=b.p && min(x,y)<=b.r && max(l,m)>=b.b)return true;
 return false;
}
bool visit(Cell box,int deep=0) {
 ++nodes;
 auto [s,t,k,x,y,w]=box.l; // z=1+s*t, t=third ray, k=imag factor
 auto [A,B,C,X,Y,W]=box.h;
 num z=S+down(s,t),Z=S+up(A,B);
 num d=S-over(up(S-sq(s),sqh(B)),2*z);
 d=max(d,S/2);
 // w=1/r3
 num N=over(Z,x)+over(S,y)+up(B,W);
 X=min(X,over(N,z));Y=min(Y,N);
 if(X<x||Y<y)return true;
 if(hits2(d,C,X,Y,x,y))return true;
 if(N>0)w=max(w,under(t,N));
 if(w>W||!W)return true;
 if(W<100000 || (w && w<10)) throw runtime_error("small radius denominator");
 num e=under(s+down(S+sq(s),t)/2,Z),f=down(S-sqh(A),t)/2-A;
 if(w){
  num r=over(S,w),l=under(S,W);
  if(hits2(e,C,X,r,x,l)||hits2(f,C,Y,r,y,l))return true;
 }
 // Loewner minimum at each lower radius, upper w
 num r=under(S,W),R=over(S,W);
 num n=under(z,x)+under(S,y)+down(t,W);
 num hlo=under(sq(2*S+down(s,t))-sqh(B),4*sqh(Z));
 num hhi=over(sqh(2*S+up(A,B))-sq(t),4*sq(z));
 // B = (z*x+y+t*r)/N
 num b=under(down(z,x)+y+down(t,r),N);
 if(b>1381*U)return true;
 if(b>1000*U){
  if(n<100000000) throw runtime_error("small normalizer");
  num D=over(up(up(up(up(S-sq(k),S-sq(s)),hhi),Z),up(B,up(B,up(x,y))+up(x+up(Z,y),R))),sq(n));
  if(b>S+D)return true;
 }
 if(b>762*U){
  num D=under(down(down(down(down(S-sqh(C),S-sqh(A)),hlo),z),down(t,down(t,down(x,y))+down(x+down(z,y),r))),sqh(N));
  num bmax=over(up(Z,x)+y+up(B,R),n);
  if(D+sq(381*U)>up(bmax,381*U))return true;
 }
 box.h[3]=X;box.h[4]=Y;box.l[5]=w;
 num scale[6]={2,3,1,1,1,1};
 int j=-1;num width=0;
 for(int i=0;i<6;i++)if((box.h[i]-box.l[i])*scale[i]>width){
    j=i;width=(box.h[i]-box.l[i])*scale[i];
 }
 if(width<=100000 || deep>120||nodes>100000000){
    cerr<<"miss "<<deep<<" "<<nodes<<endl;
    for(auto g:box.l)cerr<<double(g)/S<<" ";
    cerr<<endl;for(auto g:box.h)cerr<<double(g)/S<<" ";cerr<<endl;
    return false;
 }
 num mid=(box.h[j]+box.l[j])/2; auto other=box; box.h[j]=mid;other.l[j]=mid;
 return visit(box,deep+1)&&visit(other,deep+1);
}
int main(){
 // Positive arguments for the fixed-point products stay within signed 128-bit range.
 ifstream file("bands.txt");Band b;
 while(file>>b.d>>b.p>>b.k>>b.r>>b.b){
  if(b.d<330||b.d>1000||b.p<1||b.p>2500||b.k<0||b.k>1000||
     b.r<1||b.r>99000||b.b<0||b.b>1000)return 1;
  bands.push_back({b.d*U,b.p*U,b.k*U,b.r*U,b.b*U});
 }
 Cell root={{0,0,0,658*U,658*U,0},{S,S,S,61*S/10,61*S/10,1520*U}};
 if (bands.size()!=26) return 1;
 if(!visit(root))return 1;
 cout<<nodes<<" geometry nodes passed\n";
}
