`timescale 1ns / 1ps

module ring_osc_trng (
    input  logic        clk_50mhz,
    input  logic        rst_n,
    output logic [31:0] trng_out
);

    // //! TRNG_FLOOR: σ²_out ≤ C·σ²_in + σ²_rng
    // 4-stage ring oscillator with Von Neumann debiasing
    
    (* ALLOW_COMBINATORIAL_LOOPS = "true", DONT_TOUCH = "true" *) logic [3:0] ro_stages;
    
    assign ro_stages[0] = ~ro_stages[3];
    assign ro_stages[1] = ro_stages[0];
    assign ro_stages[2] = ro_stages[1];
    assign ro_stages[3] = ro_stages[2];
    
    logic [31:0] shift_reg;
    logic vn_prev;
    
    always_ff @(posedge clk_50mhz or negedge rst_n) begin
        if (!rst_n) begin
            shift_reg <= '0;
            vn_prev <= 1'b0;
        end else begin
            // Von Neumann debiasing (simplified extract)
            logic sample = ro_stages[3];
            if (sample != vn_prev) begin
                shift_reg <= {shift_reg[30:0], sample};
            end
            vn_prev <= sample;
        end
    end
    
    assign trng_out = shift_reg;

endmodule
