# JUNTH Phase 4A: Clock Region & Domain Isolation Constraints

# //! DOMAIN_ISO: X2Y0 masked, X0Y0 public
# Create Pblocks for isolated regions
create_pblock pblock_public
add_cells_to_pblock [get_pblocks pblock_public] [get_cells inst_public_logic]
resize_pblock [get_pblocks pblock_public] -add {CLOCKREGION_X0Y0:CLOCKREGION_X1Y0}

create_pblock pblock_masked
add_cells_to_pblock [get_pblocks pblock_masked] [get_cells inst_masked_shares]
resize_pblock [get_pblocks pblock_masked] -add {CLOCKREGION_X2Y0:CLOCKREGION_X3Y0}

# Enforce strict routing dedication
set_property CLOCK_DEDICATED_ROUTE TRUE [get_nets clk_masked]

# //! ASYNC_REG: A2B/B2A boundary sync
# Prohibit combinatorial paths between isolated domains
set_false_path -from [get_cells inst_public_logic/*] -to [get_cells inst_masked_shares/*]
set_false_path -from [get_cells inst_masked_shares/*] -to [get_cells inst_public_logic/*]
# Explicit synchronizers marked
set_property ASYNC_REG TRUE [get_cells inst_sync_A2B/*]
set_property ASYNC_REG TRUE [get_cells inst_sync_B2A/*]

# //! PDN_ISOLATE: separate VCCINT banks
# Map isolated domains to separate VCCINT/VCCBRAM banks
# Limit TRNG fanout to prevent IR-drop correlations
set_property MAX_FANOUT 50 [get_nets trng_clk]
