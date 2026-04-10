module pe_array(
    input clk,
    input rst,
    input enable,
    input [7:0] data_in,
    input [7:0] weight_in,
    input [2:0] su_select,
    output reg [15:0] data_out,
    output reg valid_out
);
    // 4 PE enable signals based on su_select
    wire pe0_en, pe1_en, pe2_en, pe3_en;
    assign pe0_en = enable;
    assign pe1_en = enable && (su_select == 3'd0 || su_select == 3'd1);
    assign pe2_en = enable && (su_select == 3'd0);
    assign pe3_en = enable && (su_select == 3'd0);

    // 4 accumulators initialized to 0 explicitly
    reg [15:0] acc0 = 16'h0000;
    reg [15:0] acc1 = 16'h0000;
    reg [15:0] acc2 = 16'h0000;
    reg [15:0] acc3 = 16'h0000;

    // valid counter
    reg [1:0] valid_counter = 2'b00;

    always @(posedge clk) begin
        if (rst) begin
            acc0 <= 16'h0000;
            acc1 <= 16'h0000;
            acc2 <= 16'h0000;
            acc3 <= 16'h0000;
            valid_counter <= 2'b00;
            valid_out <= 1'b0;
            data_out <= 16'h0000;
        end else begin
            if (pe0_en) acc0 <= acc0 + (data_in * weight_in);
            if (pe1_en) acc1 <= acc1 + (data_in * weight_in);
            if (pe2_en) acc2 <= acc2 + (data_in * weight_in);
            if (pe3_en) acc3 <= acc3 + (data_in * weight_in);

            if (enable) begin
                if (valid_counter < 2'd3)
                    valid_counter <= valid_counter + 1;
                else
                    valid_out <= 1'b1;
            end else begin
                valid_out <= 1'b0;
                valid_counter <= 2'b00;
            end

            data_out <= acc0;
        end
    end
endmodule
