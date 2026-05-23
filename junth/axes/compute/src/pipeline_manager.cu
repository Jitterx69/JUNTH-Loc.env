#include <cuda_runtime.h>
#include <stdint.h>
#include <iostream>

//! PIPELINE_ASYNC: cpu_step(i+1) || gpu_step(i)

void ExecutePipelineOverlap() {
    cudaStream_t stream;
    cudaStreamCreate(&stream);
    
    cudaEvent_t gpu_done;
    cudaEventCreate(&gpu_done);
    
    for (int i = 0; i < 100; i++) {
        // Enqueue GPU bootstrap iteration i
        // FusedNTTKernel<<<..., stream>>>(...);
        cudaEventRecord(gpu_done, stream);
        
        // While GPU executes iteration i, CPU precomputes EvalBootstrapKeyGen for i+1
        // cpu_keygen_overlap()
        
        cudaEventSynchronize(gpu_done);
    }
    
    cudaStreamDestroy(stream);
    cudaEventDestroy(gpu_done);
}
