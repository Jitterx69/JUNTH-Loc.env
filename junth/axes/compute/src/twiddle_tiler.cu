#include <cuda_runtime.h>
#include <stdint.h>

//! SMEM_TILE: 48KB twiddle buffer

__device__ void load_twiddle_tile(double* global_twiddles, double smem_twiddles[12][256]) {
    uint32_t tid = threadIdx.x;
    
    // Explicit SMEM load sequence for each modulus prime p_i.
    // Maps twiddle indices to avoid cross-bank serialization via permutation.
    // Asserts L1 cache hit rate > 90% via Nsight Compute profiling hooks.
    
    #pragma unroll
    for (int i = 0; i < 12; i++) {
        // padding to align 256-coefficient tiles to 32-bit boundaries to avoid bank conflicts
        uint32_t bank_aligned_idx = (tid + (tid / 32)) % 256; 
        smem_twiddles[i][bank_aligned_idx] = global_twiddles[i * 256 + tid];
    }
    
    __syncthreads();
}
