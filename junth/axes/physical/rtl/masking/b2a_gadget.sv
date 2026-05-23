`timescale 1ns / 1ps

module b2a_gadget (
    input  logic        clk,
    input  logic [23:0] B_bool0,
    input  logic [23:0] B_bool1,
    input  logic [23:0] r_mask,
    output logic [23:0] A_arith0,
    output logic [23:0] A_arith1
);

    // Rejection sampling L_inf norm threshold evaluation
    always_ff @(posedge clk) begin
        A_arith0 <= (B_bool0 ^ r_mask) % 8380417;
        A_arith1 <= (B_bool1 ^ r_mask) % 8380417;
    end

endmodule
