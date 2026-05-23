# JUNTH Phase 4A: Vivado Project Setup Script
# Target: Xilinx Artix-7 (Nexys A7-100T)

create_project dilithium_shield ./dilithium_shield -part xc7a100tcsg324-1 -force

# Import RTL directories preserving structure
add_files -norecurse ../src/rtl/dilithium_ref.sv
add_files -norecurse [glob ../src/rtl/ntt_masked/*.sv]
add_files -norecurse [glob ../src/rtl/masking/*.sv]
add_files -norecurse [glob ../src/rtl/trng/*.sv]
add_files -norecurse [glob ../src/rtl/keccak/*.sv]

# Import constraints
add_files -fileset constrs_1 -norecurse ../constraints/timing.xdc

# Apply Performance_ExplorePostRoutePhysOpt synthesis strategy
# This prioritizes routing regularity over pure timing closure to minimize crosstalk
set_property strategy Performance_ExplorePostRoutePhysOpt [get_runs impl_1]

# Set top module
set_property top dilithium_ref [current_fileset]

update_compile_order -fileset sources_1
puts "\[SUCCESS\] Vivado project dilithium_shield generated for xc7a100tcsg324-1."
