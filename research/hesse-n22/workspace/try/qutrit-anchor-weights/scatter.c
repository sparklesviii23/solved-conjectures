#include <stdint.h>
void scatter(double *h, int64_t *r, double *z, int n, int batches, int m){
    for(int k=0;k<batches;k++){
        for(int i=0;i<m;i++){
            double *row=h+r[i]*n;
            for(int j=0;j<m;j++)row[r[j]]+=*(z++);
        }
        r+=m;
    }
}
