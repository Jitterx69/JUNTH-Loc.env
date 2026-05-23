cmake_minimum_required(VERSION 3.20)
project(junth_compute VERSION 1.0.0 LANGUAGES CXX CUDA)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Enforce CUDA toolkit version and architecture
find_package(CUDAToolkit 12.2 REQUIRED)
if (NOT CMAKE_CUDA_ARCHITECTURES STREQUAL "80")
    message(FATAL_ERROR "JUNTH Latency Predicate requires CMAKE_CUDA_ARCHITECTURES=80 (NVIDIA A100)")
endif()

# Find OpenFHE strictly pinned to v1.2.3
find_package(OpenFHE 1.2.3 EXACT REQUIRED)

if (NOT WITH_CUDA)
    message(FATAL_ERROR "OpenFHE must be built with -DWITH_CUDA=ON to support the JUNTH CKKS baseline")
endif()

# Determinism flags for CUDA/CUBLAS
add_compile_definitions(CUBLAS_WORKSPACE_CONFIG=":4096:8")

add_executable(baseline_harness src/baseline_harness.cpp)
target_include_directories(baseline_harness PRIVATE src)
target_link_libraries(baseline_harness PRIVATE OpenFHE::binfhe OpenFHE::pke OpenFHE::core CUDA::cudart)
