// Integer matrix enclosures for tensor products of four degree-five Bernstein families.
// The exact input tables are constructed in verify.py. No floating point arithmetic.
#include <cstdint>
#include <vector>
#include <array>
#include <utility>
#include <cassert>
#include <algorithm>
#include <limits>
#include <cstdlib>
#ifndef __SIZEOF_INT128__
#error 128 bit integers required
#endif
#ifdef NDEBUG
#error keep assertions enabled
#endif
using Z = int64_t;
using I = __int128;
using namespace std;
constexpr int N=19, P=190, W=693, B=1296, J=10;
constexpr int T=52, Q=40;
constexpr Z K=Z(1)<<T, H=Z(1)<<Q;
constexpr Z D=1000000000LL*(K/H);
using Row=array<Z,B>;
using Mat=array<array<Z,N>,N>;
struct Weight {Z left,right,mid,rad;};
using Arc=array<Weight,6>;
struct Term {int i; Z c;};
struct Group {int index;array<int,4> exp;vector<Term> terms;};
struct Range {Z c,e;};
static vector<Group> S[2],G[2];
static int a[P],b[P];
static inline Z narrow(I v){
    assert(v >= -I(numeric_limits<Z>::max()) && v<=I(numeric_limits<Z>::max()));
    return Z(v);
}
static inline Z mag(Z x){assert(x!=numeric_limits<Z>::min());return x>=0?x:-x;}
static inline Z ceildiv(Z a,Z b){assert(a>=0&&b>0);return a/b+Z(a%b!=0);}
extern "C" int prepare(int sign,const Z* table,int count){
    assert(sign==0||sign==1);
    int k=0;
    for(int i=0;i<N;i++)for(int j=i;j<N;j++){a[k]=i;b[k]=j;k++;}
    assert(k==P);
    auto& A=S[sign];auto& L=G[sign];A.clear();L.clear();
    for(int j=0;j<count;j++,table+=7){
        int p=table[0],slot=table[1];
        assert(0<=p&&p<P&&-1<=slot&&slot<W);
        auto& m=slot<0?A:L;
        int target=slot<0?-1:p;
        array<int,4> ix;
        for(int i=0;i<4;i++){ix[i]=table[2+i];assert(0<=ix[i]&&ix[i]<J);}
        auto it=find_if(m.begin(),m.end(),[&](const Group& g){return g.index==target&&g.exp==ix;});
        if(it==m.end()){m.push_back(Group{target,ix,{}});it=m.end()-1;}
        it->terms.push_back(Term{slot<0?p:slot,table[6]});
    }
    return int(A.size())*10000+int(L.size());
}
// Contract the affine multiplier along the axes, starting with the fastest index.
static void enlarge(Z* dest,const Z* src,const Arc& arc,int rows,int stride){
    for(int h=0;h<rows;h++){
        const Z *x=src+2*h*stride,*y=x+stride;
        for(int i=0;i<6;i++){
            Z *z=dest+(6*h+i)*stride;
            Z l=arc[i].left,r=arc[i].right;
            for(int j=0;j<stride;j++)z[j]=Z((I(l)*x[j]+I(r)*y[j])>>T);
        }
    }
}
static void upper_error(vector<Row>& charge,int p,int k,Z e){
    int i=a[p],j=b[p];
    charge[i][k]=narrow(I(charge[i][k])+e);
    if(i!=j)charge[j][k]=narrow(I(charge[j][k])+e);
}
static void dual(vector<Row>& out,vector<Row>& charge,const Arc* arc,const Z* z,const vector<Group>& gs){
    array<Z,P> rad{};
    Row A{},Y{};
    for(auto& g:gs){
        Z xmax=0,err=0;
        for(int j=0;j<16;j++){
            I s=0,h=0;
            for(auto& t:g.terms){
                Z r=z[W*j+t.i];
                s+=I(t.c)*r;h+=mag(r);
            }
            A[j]=narrow(s/D);
            xmax=max(xmax,mag(A[j]));
            err=max(err,ceildiv(narrow(h),D));
        }
        // Coefficient rounding, one initial division, four interpolation roundings.
        int p=g.index;
        Z d=1+err+4*(1+ceildiv(xmax,K/2));
        rad[p]=narrow(I(rad[p])+d);
        enlarge(Y.data(),A.data(),arc[g.exp[3]+3*J],8,1);
        enlarge(A.data(),Y.data(),arc[g.exp[2]+2*J],4,6);
        enlarge(Y.data(),A.data(),arc[g.exp[1]+J],2,36);
        enlarge(A.data(),Y.data(),arc[g.exp[0]],1,216);
        for(int k=0;k<B;k++)out[p][k]=narrow(I(out[p][k])-A[k]);
    }
    for(int p=0;p<P;p++)for(int k=0;k<B;k++)upper_error(charge,p,k,rad[p]);
}
static inline Range more(Range x,Weight y){
    Z c=narrow((I(x.c)*y.mid)>>T);
    I u=I(mag(x.c))*y.rad+I(x.e)*(mag(y.mid)+y.rad);
    return {c,narrow(2+(u>>T))};
}
static void score(vector<Row>& out,vector<Row>& charge,const Arc* arc,const vector<Group>& gs){
    array<Range,B> tmp;
    for(auto& g:gs){
        int k=0;
        for(auto x:arc[g.exp[0]]){
            Range a{x.mid,x.rad};
            for(auto y:arc[J+g.exp[1]]){
                Range b=more(a,y);
                for(auto w:arc[2*J+g.exp[2]]){
                    Range c=more(b,w);
                    for(auto v:arc[3*J+g.exp[3]])tmp[k++]=more(c,v);
                }
            }
        }
        assert(k==B);
        for(auto t:g.terms)for(int j=0;j<B;j++){
            Range r=tmp[j]; int p=t.i;
            I u=I(mag(t.c))*r.e+mag(r.c)+r.e;
            Z e=narrow(2+(u>>(2*T-Q)));
            out[p][j]=narrow(I(out[p][j])+((I(t.c)*r.c)>>(2*T-Q)));
            upper_error(charge,p,j,e);
        }
    }
}
// Prove strict positivity using lower bounds on Schur complements.
// For i fixed, approximate a_{ij} a_{ik}/a_{ii} by truncating a_{ik}/a_{ii}
// to 50 binary places, then rounding the product to the nearest integer. The diagonal penalty
// dominates the row sum of all possible absolute errors. If the ratio is too
// large use direct division and a one-unit error bound.
static bool positive(Mat& M,int n){
    for(int i=0;i<n;i++){
        Z d=M[i][i];if(d<=0)return false;
        if(i+1==n)break;
        Z rmax=0;
        for(int j=i+1;j<n;j++)rmax=max(rmax,mag(M[i][j]));
        constexpr Z scale=Z(1)<<50;
        bool fast=I(rmax)<I(d)*8000;
        if(fast){
            Z err=(rmax<=scale/2?1:1+ceildiv(rmax,scale))*(n-1-i);
            Z t[N];
            for(int j=i+1;j<n;j++)t[j]=narrow(I(M[i][j])*scale/d);
            for(int j=i+1;j<n;j++){
                M[j][j]=narrow(I(M[j][j])-err);
                Z v=M[i][j];
                for(int l=j;l<n;l++)M[j][l]=narrow(I(M[j][l])-((I(v)*t[l]+scale/2)>>50));
            }
        }else for(int j=i+1;j<n;j++){
            M[j][j]=narrow(I(M[j][j])-(n-1-i));
            for(int l=j;l<n;l++)M[j][l]=narrow(I(M[j][l])-I(M[i][j])*M[i][l]/d);
        }
    }
    return true;
}
extern "C" int vertex(const Z* z){
    static constexpr int dim[]={1,1,4,4,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,
        3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,6,6,3,3,6,6,3,3,6,6,1,1,1,3,3,3,3,3,3};
    static_assert(sizeof(dim)/sizeof(int)==63);
    int off=0;
    for(int n:dim){
        Mat M{};
        for(int i=0;i<2*n;i++)for(int j=i;j<2*n;j++){
            int u=i%n,v=j%n;
            int k=max(u,v),h=min(u,v);
            M[i][j]=(i<n&&j>=n)?((v>u)-(v<u))*z[off+h*n+k]:z[off+k*n+h];
        }
        if(!positive(M,2*n))return off+1;
        off+=n*n;
    }
    assert(off==W);return 0;
}
static_assert(sizeof(Arc)==6*4*sizeof(Z));
extern "C" int checkBox(int sign,const Z* src,const Z* z,Z* sample){
    assert(sign==0||sign==1);
    Arc arcs[J*4];
    for(int i=0;i<J*4;i++)for(auto& x:arcs[i]){
        x={src[0],src[1],src[2],src[3]};src+=4;
        assert(x.left>=0 && x.right>=0 && I(x.left)+x.right<=K);
        assert(x.rad>=0&&I(mag(x.mid))+x.rad<=4*K);
    }
    for(int i=0;i<W*16;i++)assert(mag(z[i])<=1000000000000000LL);
    vector<Row> out(P,Row{}),charge(N,Row{});
    dual(out,charge,arcs,z,G[sign]);
    score(out,charge,arcs,S[sign]);
    int fail=0;
    for(int k=0;k<B;k++){
        Mat M;
        for(int p=0;p<P;p++)M[a[p]][b[p]]=out[p][k];
        for(int i=0;i<N;i++)M[i][i]=narrow(I(M[i][i])-charge[i][k]);
        if(sample)for(int p=0;p<P;p++)sample[k*P+p]=M[a[p]][b[p]];
        if(!positive(M,N)){if(!sample)return k+1;fail=k+1;}
    }
    return fail;
}
