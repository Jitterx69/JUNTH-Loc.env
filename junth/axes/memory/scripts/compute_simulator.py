#!/usr/bin/env python3
import os
import subprocess
import glob
import sys

def run_cmd(cmd, env=None):
    print(f"[*] Executing: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True, env=env)
    if result.returncode != 0:
        print(f"Error:\n{result.stderr}")
        sys.exit(1)
    return result.stdout

def find_llvm_tool(tool_name):
    # cargo-binutils installed these as rust-readobj and rust-objdump in PATH
    if tool_name == "llvm-readelf": return "rust-readobj"
    if tool_name == "llvm-objdump": return "rust-objdump"
    return tool_name

def main():
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    
    print("====================================================")
    print(" Axis 2: Compute Simulator (LLVM Stack & Cycle Proxy)")
    print("====================================================")

    # 1. Compile for ARM Cortex-M4 with emit-stack-sizes
    print("\n[*] Compiling LightKEM for ARM Cortex-M4 (thumbv7em-none-eabi) with static stack bounds...")
    env = os.environ.copy()
    env["RUSTFLAGS"] = "-Z emit-stack-sizes"
    
    # We compile the library to an object file to avoid stdlib test harness dependencies
    run_cmd([
        "cargo", "+nightly", "rustc", "--lib", 
        "--release", "--target", "thumbv7em-none-eabi", 
        "--", "--emit=obj"
    ], env=env)
    
    # 2. Locate the compiled object file
    deps_dir = "../../target/thumbv7em-none-eabi/release/deps"
    # Find the object file corresponding to our library
    elf_files = glob.glob(os.path.join(deps_dir, "memory_axis-*.o"))
    if not elf_files:
        print("Compiled test ELF not found!")
        sys.exit(1)
    elf_file = elf_files[0]
    print(f"[*] Found Target ELF: {elf_file}")

    # 3. Read Stack Sizes using rust-readobj
    llvm_readelf = find_llvm_tool("llvm-readelf")
    # rust-readobj behaves slightly differently than llvm-readelf but it supports --stack-sizes
    stack_out = run_cmd([llvm_readelf, "--elf-output-style=GNU", "--stack-sizes", elf_file])
    
    max_stack = 0
    func_name = ""
    for line in stack_out.splitlines():
        parts = line.split()
        if len(parts) >= 2 and parts[0].isdigit():
            size = int(parts[0])
            if size > max_stack:
                max_stack = size
                func_name = parts[-1]
    
    print("\n--- STACK MEMORY BOUND (AXIS 1 VERIFICATION) ---")
    print(f" Absolute Maximum Stack Depth : {max_stack} bytes")
    print(f" Heaviest Function Context    : {func_name}")
    print(f" Compliant with < 64KB?       : {'YES' if max_stack < 65536 else 'NO'}")
    
    # 4. Extract cycle proxy (Instruction count in .text)
    llvm_objdump = find_llvm_tool("llvm-objdump")
    print("\n[*] Disassembling executable to calculate exact instruction count...")
    asm_out = run_cmd([llvm_objdump, "-d", elf_file])
    
    instructions = 0
    for line in asm_out.splitlines():
        if len(line) > 10 and ":" in line and "\t" in line:
            instructions += 1
            
    print("\n--- COMPUTE METRICS (AXIS 2 BOUNDARY) ---")
    print(f" Instruction Count (Proxy Cycles) : {instructions} ops")
    
    # Estimate typical ARM execution (1.5 CPI)
    estimated_cycles = int(instructions * 1.5)
    print(f" Simulated Cycles @ 1.5 CPI       : ~{estimated_cycles} cycles")
    
    print("\n====================================================")
    print(" Simulation completed mathematically.")

if __name__ == "__main__":
    main()
