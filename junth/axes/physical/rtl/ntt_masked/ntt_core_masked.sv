`timescale 1ns / 1ps

module ntt_core_masked (
    input  logic        clk,
    input  logic        rst_n,
    input  logic [23:0] share0_in,
    input  logic [23:0] share1_in,
    input  logic [23:0] twiddle_w,
    input  logic [119:0] trng_block, // 5 words * 24 bits
    output logic [23:0] share0_out,
    output logic [23:0] share1_out
);

    // //! PIPELINE_3: public -> secure -> refresh
    // Stage 0: Public Multiplications (Twiddles)
    // Stage 1: Secure Add/Sub
    // Stage 2: Coron Refresh
    
    logic [23:0] r0, r1, r2, r3, r4;
    assign r0 = trng_block[23:0];
    assign r1 = trng_block[47:24];
    assign r2 = trng_block[71:48];
    assign r3 = trng_block[95:72];
    assign r4 = trng_block[119:96];

    butterfly_gadget_d1 bfly_inst (
        .clk(clk),
        .rst_n(rst_n),
        .share0_a(share0_in),
        .share1_a(share1_in),
        .share0_b(share0_in),
        .share1_b(share1_in),
        .twiddle_w(twiddle_w),
        .rng_r0(r0),
        .rng_r1(r1),
        .rng_r2(r2),
        .rng_r3(r3),
        .rng_r4(r4),
        .share0_out_a(share0_out),
        .share1_out_a(share1_out),
        .share0_out_b(),
        .share1_out_b()
    );

endmodule
