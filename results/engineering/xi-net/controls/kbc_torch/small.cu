// (c) 2026 Vlad-Andrei Pomirleanu
// Vlad-Andrei Pomirleanu
extern "C" __global__ void chol(const float* a,float* out,int count){
        unsigned int b = blockIdx.x * blockDim.x + threadIdx.x; if (b >= count) return;
        float L[N * N];
        float X[N * N];
        float tr = 0.0f;
        for (int i = 0; i < N; ++i) tr += a[b * N * N + i * N + i];
        float floor_ = 1e-7f * tr / N + 1e-30f;
        for (int j = 0; j < N; ++j) {
            float d = a[b * N * N + j * N + j];
            for (int k = 0; k < j; ++k) d -= L[j * N + k] * L[j * N + k];
            d = sqrt(max(d, floor_));
            L[j * N + j] = d;
            for (int i = j + 1; i < N; ++i) {
                float s = a[b * N * N + i * N + j];
                for (int k = 0; k < j; ++k) s -= L[i * N + k] * L[j * N + k];
                L[i * N + j] = s / d;
            }
        }
        for (int j = 0; j < N; ++j) {
            for (int i = 0; i < j; ++i) X[i * N + j] = 0.0f;
            X[j * N + j] = 1.0f / L[j * N + j];
            for (int i = j + 1; i < N; ++i) {
                float s = 0.0f;
                for (int k = j; k < i; ++k) s -= L[i * N + k] * X[k * N + j];
                X[i * N + j] = s / L[i * N + i];
            }
        }
        for (int i = 0; i < N * N; ++i) out[b * N * N + i] = X[i];
    }
extern "C" __global__ void jac(const float* a,float* w,float* v){
        unsigned int b = blockIdx.x;
        constexpr int lanes=8;
        int t = threadIdx.x % (N/2), lane = threadIdx.x/(N/2);
        __shared__ float A[N*N], V[N*N];
        for (int j=threadIdx.x;j<N*N;j+=blockDim.x) {
            A[j]=a[j];
            V[j]=(j/N==j%N);
        }
        __syncthreads();
        for (int sweep = 0; sweep < SWEEPS; ++sweep)
            for (int r = 0; r < N - 1; ++r) {
                int p = (t == 0) ? 0 : 1 + ((t - 1 + r) % (N - 1));
                int q = 1 + ((N - 2 - t + r) % (N - 1));
                if (p > q) { int h = p; p = q; q = h; }
                float app = A[p * N + p], aqq = A[q * N + q], apq = A[p * N + q];
                float c = 1.0f, s = 0.0f;
                if (abs(apq) > 1e-30f) {
                    float th = (aqq - app) / (2.0f * apq);
                    float tn = (th >= 0.0f ? 1.0f : -1.0f) / (abs(th) + sqrt(1.0f + th * th));
                    if (!isfinite(tn)) tn = 0.0f;
                    c = 1.0f / sqrt(1.0f + tn * tn);
                    s = tn * c;
                }
                __syncthreads();
                for (int k = lane; k < N; k+=lanes) {
                    float x = A[k * N + p], y = A[k * N + q];
                    A[k * N + p] = c * x - s * y;
                    A[k * N + q] = s * x + c * y;
                    float vx = V[k * N + p], vy = V[k * N + q];
                    V[k * N + p] = c * vx - s * vy;
                    V[k * N + q] = s * vx + c * vy;
                }
                __syncthreads();
                for (int k = lane; k < N; k+=lanes) {
                    float x = A[p * N + k], y = A[q * N + k];
                    A[p * N + k] = c * x - s * y;
                    A[q * N + k] = s * x + c * y;
                }
                __syncthreads();
            }
        if (threadIdx.x < N) w[threadIdx.x]=A[threadIdx.x*(N+1)];
        for(int j=threadIdx.x;j<N*N;j+=blockDim.x) v[j]=V[j];
}
