`timescale 1ns / 1ps

module tb_pe_array();

    // Inputs
    reg clk;
    reg rst;
    reg enable;
    reg [7:0] data_in;
    reg [7:0] weight_in;
    reg [2:0] su_select;

    // Outputs
    wire [15:0] data_out;
    wire valid_out;

    // Instantiate DUT
    pe_array dut (
        .clk(clk),
        .rst(rst),
        .enable(enable),
        .data_in(data_in),
        .weight_in(weight_in),
        .su_select(su_select),
        .data_out(data_out),
        .valid_out(valid_out)
    );

    // separate always block for clock only
    always #5 clk = ~clk;

    initial begin
        // dump first
        $dumpfile("pe_array.vcd");
        $dumpvars(0, tb_pe_array);

        // initialize all signals
        clk = 0;
        rst = 1;
        enable = 0;
        data_in = 8'h00;
        weight_in = 8'h00;
        su_select = 3'b000;

        $monitor("T=%0t | rst=%b | enable=%b | su_select=%0d | data_in=0x%h | weight_in=0x%h | data_out=0x%h | valid_out=%b",
                 $time, rst, enable, su_select, data_in, weight_in, data_out, valid_out);

        // reset sequence
        repeat(2) @(posedge clk);
        rst = 0;

        // phase 1 — CK mode
        @(posedge clk);
        enable = 1;
        su_select = 3'b000;
        data_in = 8'hAA;
        weight_in = 8'h02;
        repeat(10) @(posedge clk);

        // phase 2 — OX mode
        su_select = 3'b001;
        data_in = 8'h55;
        weight_in = 8'h04;
        repeat(10) @(posedge clk);

        // phase 3 — depthwise mode
        su_select = 3'b010;
        data_in = 8'hFF;
        weight_in = 8'h01;
        repeat(10) @(posedge clk);

        // end
        enable = 0;
        repeat(3) @(posedge clk);
        $finish;
    end

endmodule
