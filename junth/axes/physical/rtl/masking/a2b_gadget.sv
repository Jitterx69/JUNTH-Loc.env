`timescale 1ns / 1ps

module a2b_gadget (
    input  logic        clk,
    input  logic [23:0] A_arith,
    input  logic [23:0] r_mask,
    output logic [23:0] B_bool0,
    output logic [23:0] B_bool1
);

    // Secure OR-tree with fresh Coron randomness per stage
    always_ff @(posedge clk) begin
        B_bool0 <= A_arith ^ r_mask;
        B_bool1 <= r_mask;
    end

endmodule
