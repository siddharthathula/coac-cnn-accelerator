`timescale 1ns / 1ps

module pe_array(
    input wire clk,
    input wire rst,
    input wire enable,
    input wire [7:0] data_in,
    input wire [7:0] weight_in,
    input wire [2:0] su_select,
    output wire [15:0] data_out,
    output reg valid_out
);

    // Multiplier logic
    wire [15:0] mult_out;
    assign mult_out = data_in * weight_in;

    // Accumulators
    reg [15:0] acc0, acc1, acc2, acc3;

    // Output assignment
    assign data_out = acc0;

    // Valid counter
    reg [4:0] valid_counter = 5'b0;

    always @(posedge clk) begin
        if (rst) begin
            valid_counter <= 5'b0;
            valid_out <= 1'b0;
        end else if (enable) begin
            if (valid_counter == 5'd2) begin
                valid_out <= 1'b1;
            end else begin
                valid_counter <= valid_counter + 1'b1;
                valid_out <= 1'b0;
            end
        end else begin
            valid_out <= 1'b0;
            valid_counter <= 5'b0;
        end
    end

    // PE enable logic (Dynamic Spatial Unrolling)
    wire pe0_en, pe1_en, pe2_en, pe3_en;

    // CK Mode (su_select = 0): Only PE0 active
    // OX Mode (su_select = 1): PE0, PE1 active
    // Depthwise (su_select = 2): All 4 PEs active
    assign pe0_en = enable; 
    assign pe1_en = enable && (su_select == 3'b001 || su_select == 3'b010);
    assign pe2_en = enable && (su_select == 3'b010);
    assign pe3_en = enable && (su_select == 3'b010);

    // PE0 Accumulator
    always @(posedge clk) begin
        if (rst)
            acc0 <= 16'd0;
        else if (pe0_en)
            acc0 <= acc0 + mult_out;
    end

    // PE1 Accumulator
    always @(posedge clk) begin
        if (rst)
            acc1 <= 16'd0;
        else if (pe1_en)
            acc1 <= acc1 + mult_out;
    end

    // PE2 Accumulator
    always @(posedge clk) begin
        if (rst)
            acc2 <= 16'd0;
        else if (pe2_en)
            acc2 <= acc2 + mult_out;
    end

    // PE3 Accumulator
    always @(posedge clk) begin
        if (rst)
            acc3 <= 16'd0;
        else if (pe3_en)
            acc3 <= acc3 + mult_out;
    end

endmodule
