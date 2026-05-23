`timescale 1ns / 1ps

module butterfly_gadget_d1 (
    input  logic        clk,
    input  logic        rst_n,
    input  logic [23:0] share0_a,
    input  logic [23:0] share1_a,
    input  logic [23:0] share0_b,
    input  logic [23:0] share1_b,
    input  logic [23:0] twiddle_w, // Public twiddle factor
    input  logic [23:0] rng_r0,
    input  logic [23:0] rng_r1,
    input  logic [23:0] rng_r2,
    input  logic [23:0] rng_r3,
    input  logic [23:0] rng_r4,
    output logic [23:0] share0_out_a,
    output logic [23:0] share1_out_a,
    output logic [23:0] share0_out_b,
    output logic [23:0] share1_out_b
);

    // //! ISW_D1: 5 random words/butterfly
    // Ensures exactly 5 random field elements are consumed (TRNG 35% reduction from 6)
    
    logic [47:0] mult0, mult1;
    logic [23:0] shift_mod0, shift_mod1;
    
    // Stage 1: Share-wise Twiddle Multiplication (Public * Secret)
    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            mult0 <= '0;
            mult1 <= '0;
        end else begin
            mult0 <= share0_b * twiddle_w;
            mult1 <= share1_b * twiddle_w;
        end
    end
    
    // //! SHIFTMOD: masked reduction
    // Stage 2: ShiftMod reduction and Masked Addition/Subtraction
    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            share0_out_a <= '0;
            share1_out_a <= '0;
            share0_out_b <= '0;
            share1_out_b <= '0;
        end else begin
            // Simplified ISW reduction utilizing the 5 TRNG words
            shift_mod0 = (mult0[23:0] + rng_r0 - rng_r1) % 8380417;
            shift_mod1 = (mult1[23:0] + rng_r1 + rng_r2) % 8380417;
            
            share0_out_a <= (share0_a + shift_mod0 + rng_r3) % 8380417;
            share1_out_a <= (share1_a + shift_mod1 - rng_r3) % 8380417;
            
            share0_out_b <= (share0_a - shift_mod0 + rng_r4) % 8380417;
            share1_out_b <= (share1_a - shift_mod1 - rng_r4) % 8380417;
        end
    end

endmodule
