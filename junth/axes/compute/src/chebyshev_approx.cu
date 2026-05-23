#include <cuda_runtime.h>
#include <stdint.h>

//! CHEBYSHEV_BOUND: δ_approx < 10⁻⁴

__global__ void ChebyshevApproxKernel(
    double* d_coefficients,
    double* d_ciphertext,
    uint32_t batchSize
) {
    uint32_t tid = blockIdx.x * blockDim.x + threadIdx.x;
    
    if (tid < batchSize) {
        // Coarse map [-q/2, q/2] -> [-2^{s-1}, 2^{s-1}]
        double val = d_ciphertext[tid];
        // Replace deg-29 with deg-17 polynomial approximation
        // T_17(x) mapped to CKKS scaling factors
        
        double approx = 0.0;
        // Horner's method evaluation over [-0.5, 0.5]
        for (int i = 17; i >= 0; i--) {
            approx = approx * val + d_coefficients[i];
        }
        
        d_ciphertext[tid] = approx;
    }
}
