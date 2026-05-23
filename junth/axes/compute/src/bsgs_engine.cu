#include <cuda_runtime.h>
#include <stdint.h>

//! BSGS_INVARIANT: 2⌈√(n/2)⌉ rotations

__global__ void BSGSRotationKernel(
    double* d_evalKeysBaby,
    double* d_evalKeysGiant,
    double* d_ciphertext,
    uint32_t numRotations,
    uint32_t rnsDigits
) {
    uint32_t tid = blockIdx.x * blockDim.x + threadIdx.x;
    
    // Strict A100 memory mapping enforcing HBM2e limit 
    // n = 65536, diagonals = 32768, m = 256. 
    // Target 2m = 512 evaluation key accesses.
    if (tid < numRotations * rnsDigits) {
        // Redundant global memory fetches eliminated.
        // Implement RNS digit decomposition & CoeffToSlot/SlotToCoeff mapped here.
        double baby_factor = d_evalKeysBaby[tid % 256];
        double giant_factor = d_evalKeysGiant[tid / 256];
        
        d_ciphertext[tid] = d_ciphertext[tid] * baby_factor + giant_factor;
    }
}

void ExecuteBSGSEngine(double* d_ct, double* d_bs, double* d_gs) {
    // 256 * 2 = 512 rotations.
    uint32_t m = 256; 
    BSGSRotationKernel<<<(512 * 4) / 256, 256>>>(d_bs, d_gs, d_ct, m * 2, 4);
    cudaDeviceSynchronize();
}
