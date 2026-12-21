// (c) 2026 Vlad-Andrei Pomirleanu
// Residual-proportional pivot sampling and an independent 8 by 8 spectral diagnostic.
// Shared scratch belongs to the stream. Each caller processes its slices in order.
#pragma once
#include <Accelerate/Accelerate.h>
#include <algorithm>
#include <cmath>

#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wdeprecated-declarations"
struct Spectrum3 {
    static constexpr int rows=128,dims=16,r=8;
    alignas(64) float raw[rows*dims],embed[rows*dims],gram[rows*rows];
    alignas(64) double factor[r*rows],residual[rows],matrix[r*r],work[64*r],eig[r];
    BNNSFilter filter=nullptr;
    int samples=0;
    double trace_error=0,negative=0;
    Spectrum3(){
        BNNSLayerParametersActivation params{};
        params.i_desc.layout=BNNSDataLayoutVector;
        params.i_desc.size[0]=rows*dims;
        params.i_desc.stride[0]=1;
        params.i_desc.data_type=BNNSDataTypeFloat32;
        params.o_desc=params.i_desc;
        params.activation.function=BNNSActivationFunctionTanh;
        filter=BNNSFilterCreateLayerActivation(&params,nullptr);
    }
    ~Spectrum3(){if(filter)BNNSFilterDestroy(filter);}
    void clear(){samples=0;trace_error=negative=0;}
    bool apply(const Germ* g,int start,int end){
        if(!filter || start>=end)return false;
        int n=std::min(rows,end-start);
        std::fill_n(raw,rows*dims,0.f);
        for(int i=0;i<n;i++){
            const auto& a=g[start+(2*i+1)*(end-start)/(2*n)];
            auto u=raw+dims*i;
            for(int j=0;j<8;j++)u[j]=a.d[j]/2048.f;
            for(int j=0;j<3;j++)u[j+8]=a.x[j]*.125f;
            u[11]=a.state/255.f;
            u[12+a.symbol]=1.f;
        }
        if(BNNSFilterApply(filter,raw,embed))return false;
        cblas_sgemm(CblasRowMajor,CblasNoTrans,CblasTrans,n,n,dims,1.f,embed,dims,embed,dims,0.f,gram,n);
        double total=0.;
        for(int i=0;i<n;i++){
            gram[n*i+i]+=.0001f;
            residual[i]=gram[n*i+i];total+=residual[i];
        }
        int perm[r]={};
        for(int k=0;k<std::min(r,n);k++){
            double mass=0.;
            for(int i=0;i<n;i++)mass+=residual[i];
            if(!(mass>0.))return false;
            double pick=mass*(double(key3(0x331d17ULL+start,k)>>11)*0x1p-53);
            int p=0;
            while(p+1<n && pick>=residual[p])pick-=residual[p++];
            if(!(residual[p]>0.))return false;
            perm[k]=p;
            double u=std::sqrt(residual[p]);
            for(int i=0;i<n;i++){
                double v=gram[i*n+p];
                for(int j=0;j<k;j++)v-=factor[j*n+i]*factor[j*n+p];
                factor[k*n+i]=v/u;
                residual[i]=std::max(0.,residual[i]-v*v/(u*u));
            }
            residual[p]=0.;
        }
        double remaining=0.;
        for(int i=0;i<n;i++)remaining+=residual[i];
        trace_error=std::max(trace_error,remaining/total);
        int rank=std::min(n,r);
        double row[r]={},avg=0.;
        for(int i=0;i<rank;i++)for(int j=0;j<rank;j++){
            int a=perm[i],b=perm[j];
            double v=double(gram[a*n+b])-.5*(double(gram[a*n+a])+gram[b*n+b]);
            matrix[i*rank+j]=v;
            row[i]+=v/rank;
            avg+=v/(rank*rank);
        }
        for(int i=0;i<rank;i++)for(int j=0;j<rank;j++)
            matrix[i*rank+j]+=avg-row[i]-row[j];
        int info=0,lwork=64*r;
        char job='N',tri='U';
        dsyev_(&job,&tri,&rank,matrix,&rank,eig,work,&lwork,&info);
        if(info || !std::isfinite(eig[0]) || !std::isfinite(trace_error))return false;
        negative=std::max(negative,std::max(0.,-eig[0]));
        samples++;
        return true;
    }
};
#pragma clang diagnostic pop
