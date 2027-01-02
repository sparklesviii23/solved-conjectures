// Exact mixed Bernstein replay. Requires GMP, e.g. g++ -O3 -std=c++17
// angular_cells.cpp -lgmpxx -lgmp -o angular_cells
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <vector>
#include <iostream>
#include <fstream>
#include <stdexcept>
#include <cstdint>
using namespace std;
using Z=mpz_class;
const Z W=10000000000000L, E=300000000000L, A=16920402707L; // alpha0=A/E
const Z D=Z(1)<<60,U=Z(634803334274L)<<20;
struct C {
    Z x,y;
    C():x(0),y(0){}
    C(Z x,Z y):x(x),y(y){}
    C operator-()const{return C(-x,-y);}
    C operator-(const C&b)const{return C(x-b.x,y-b.y);}
    C operator+(const C&b)const{return C(x+b.x,y+b.y);}
    C operator*(const C&b)const{return C(x*b.x-y*b.y,y*b.x+x*b.y);}
    C operator*(const Z&b)const{return C(x*b,y*b);}
    C star()const{return C(x,-y);}
    Z norm()const{return x*x+y*y;}
    void operator+=(const C&b){x+=b.x;y+=b.y;}
};
using M=array<array<C,3>,3>;
using Box=array<Z,4>;
struct Band {long d,p,k,r,b;};
vector<Band> bands;
vector<array<M,2>> table;
void ensure(bool t){if(!t)throw runtime_error("invalid certificate");}
ifstream input("cells.bin",ios::binary);
int cells=0,central=0;
long integer(int n){
    uint64_t z=0;
    for(int i=0;i<n;i++){
        int v=input.get();ensure(v>=0);z|=uint64_t(v)<<(8*i);
    }
    if(z>>63)return -1L-long(~z);
    return long(z);
}
// A Hermitian matrix is encoded by diagonals (third omitted if fixed trace),
// then upper off-diagonal real parts followed by imaginary parts.
M read(const Z* v,bool binary,const Z& e){
    M m;
    for(int i=0;i<3;i++)m[i][i].x=v[i];
    if(!binary)m[2][2].x=e-v[0]-v[1];
    v+=binary?3:2;
    for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){
        m[i][j]=C(v[0],v[3]);m[j][i]=m[i][j].star();v++;
    }
    return m;
}
bool positive(const M&m){
    const Z &a=m[0][0].x,&b=m[1][1].x,&c=m[2][2].x;
    const C &f=m[0][1],&g=m[0][2],&h=m[1][2];
    return a>0 && a*b>f.norm() &&
        a*b*c+2*(f*h*g.star()).x>a*h.norm()+b*g.norm()+c*f.norm();
}
void load(){
    long count=integer(4);ensure(count>0 && count<=500000);
    table.resize(count);
    for(auto& row:table){
        Z v[34];
        for(auto& n:v)n=integer(8);
        Z t[2]={v[16]+v[17]+v[18],v[25]+v[26]+v[27]};
        Z e=W-t[0]-t[1];ensure(e>0);
        M F;
        for(int i=0;i<3;i++)F[i][i].x=e;
        for(int s=0;s<2;s++){
            M T=read(v+8*s,false,e),B=read(v+16+9*s,true,e);
            ensure(positive(T)&&positive(B));
            for(int i=0;i<3;i++)for(int j=0;j<3;j++){
                F[i][j]=F[i][j]-T[i][j];
                row[s][i][j]=-(T[i][j]+B[i][j])*E;
                if(i==j)row[s][i][j].x+=A*(e+t[s]);
            }
        }
        ensure(positive(F));
        ensure((F[0][0].x-v[16]-v[25])*E+(E-2*A)*(t[0]+t[1])<=A*e);
    }
}
// Test whether the box might meet any angular band. All coordinates are
// nonnegative and ordered by q_plus <= q_minus.
bool eligible(const Box&l,const Box&h,bool skip50=false){
    if(l[0]>h[1])return false;
    Z d2=D*D,d6=d2*d2*d2;
    Z low=(d2+l[2]*l[2])*(d2+l[3]*l[3]);
    Z high=(d2+h[2]*h[2])*(d2+h[3]*h[3]);
    if(min(h[0],h[1])*min(h[0],h[1])*high*1000000 < 658*658*d6)return false;
    for(auto b:bands){
        if(skip50 && b.d>=500)continue;
        if(l[2]*l[2]*(1000+b.d)>(1000-b.d)*d2)continue;
        if(h[3]*h[3]*(1000+b.k)<(1000-b.k)*d2)continue;
        if(l[0]*l[1]*low*1000>b.p*d6)continue;
        if(l[0]*l[0]*low*1000000>b.r*b.r*d6)continue;
        if(h[1]*h[1]*high*1000000<b.b*b.b*d6)continue;
        return true;
    }
    return false;
}
int code(int j,int b){return (j&1)+b*((j>>1)&1)+b*b*((j>>2)&1);}
void edge(const Box&l,const Box&h,int side,int other,const array<long,16>&ids){
    // Variables are q_side, u, y. Opposite radius is at one endpoint.
    const M *F[8]; C B[8][2];
    const Z H=D*D*D;
    for(int j=0;j<8;j++){
        int idx=(j&3)+(side?((j&4)+other*8):((j&4)*2+other*4));
        F[j]=&table[ids[idx]][side];
        Z q=(j&4?h:l)[side],u=(j&2?h:l)[2],y=(j&1?h:l)[3];
        Z sign=side?-1:1;
        B[j][0]=C(-q*u*D,sign*q*D*D);
        B[j][1]=C(-q*y*u,-sign*q*y*D);
    }
    // Products of multilinear Bernstein polynomials are convolutions
    // of their corner entries, divided by positive binomial factors.
    C FB[27][3][2];
    for(int i=0;i<8;i++)for(int j=0;j<8;j++){
        int k=code(i,3)+code(j,3);
        for(int a=0;a<3;a++)for(int b=0;b<2;b++)
            FB[k][a][b]+=(*F[i])[a][0]*B[j][b]+(*F[i])[a][b+1]*H;
    }
    C total[64][3];
    for(int i=0;i<8;i++)for(int j=0;j<27;j++){
        int k=code(i,4)+j%3+(j/3%3)*4+j/9*16;
        for(int a=0;a<2;a++)for(int b=a;b<2;b++)
            total[k][a+b]+=B[i][a].star()*FB[j][0][b]+FB[j][a+1][b]*H;
    }
    for(auto& z:total){
        ensure(z[0].y==0&&z[2].y==0);
        ensure(z[0].x>0&&z[0].x*z[2].x>z[1].norm());
    }
}
void visit(Box l,Box h,int depth=0){
    ensure(depth<=90);
    int op=integer(1);
    if(op==0){
        if(!eligible(l,h))return;
        ensure(min(l[0],l[1])*10000>=6264*D&&max(h[0],h[1])*10000<=6272*D);
        ensure(l[2]*100000>=57725*D&&h[3]*1000<=D);
        ensure(!eligible(l,h,true));
        central++;return;
    }
    if(op==5){
        array<long,16>ids;
        for(auto& id:ids){id=integer(4);ensure(id>=0&&size_t(id)<table.size());}
        for(int side=0;side<2;side++)for(int other=0;other<2;other++)
            edge(l,h,side,other,ids);
        cells++;return;
    }
    ensure(1<=op&&op<=4);
    int i=op-1;Z x=(l[i]+h[i])/2;ensure(l[i]<x&&x<h[i]);
    auto L=l,R=h;R[i]=x;L[i]=x;
    visit(l,R,depth+1);
    visit(L,h,depth+1);
}
int main(){
    static_assert(sizeof(long)>=8);
    ifstream file("bands.txt");Band b;
    while(file>>b.d>>b.p>>b.k>>b.r>>b.b){
        ensure(b.d>=330&&b.p<=2500&&b.d<=1000&&b.p>0&&b.r<=99000&&b.r>0&&b.b>=0&&b.b<=1000);
        bands.push_back(b);
    }
    ensure(bands.size()==26);
    ensure(670*32*32<1330*23*23);
    ensure(375*375L*2*(32*32+23*23)<658*658L*32*32);
    ensure(1625L*1625>2500*1000 && 658*4>2500);
    load();cout<<table.size()<<" vertices"<<endl;
    Z cuts[]={0,D/2,U,D*11/16,D*23/32};
    for(int i=0;i<4;i++){
        visit({D*3/8,D*3/8,cuts[i],0},{D*13/8,D*4,cuts[i+1],D});
        cout<<cells<<" cumulative Bernstein cells; "<<central<<" critical cells"<<endl;
    }
    ensure(input.peek()==-1);
}
